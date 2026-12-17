# -*- coding: utf-8 -*-
"""Unité 1 — MEINE GESCHICHTE (Mon histoire).

Thème du manuel : mon histoire et mon parcours personnel.
Objectifs : présenter une personne · parler de ses expériences en Allemagne ·
raconter sa propre histoire · parler de son apprentissage des langues · donner
des conseils pour apprendre une langue · expliquer ses objectifs linguistiques.

Grammaire du sommaire : Perfekt (révision) · Partizipien ohne ge- ·
Possessivartikel.

Trois leçons progressives :
  l01 — présenter une personne et son parcours (Perfekt, révision) ;
  l02 — raconter ses expériences en Allemagne (Partizipien ohne ge-) ;
  l03 — apprendre une langue, conseils et objectifs (Possessivartikel).

**Contenu original.** Aucun texte, dialogue ou exercice du manuel n'est
reproduit : les situations et les personnages sont inventés.
"""
from __future__ import annotations

from ._util import (appariement, completion, dialogue, dictee, exercice, grammaire,
                    lecon, module, mot, ordre, production, qcm, traduction,
                    vrai_faux)

CLE = "u01"

LEÇONS = [
    # =====================================================================
    # L01 — Présenter une personne et son parcours
    # =====================================================================
    lecon(
        cle=f"{CLE}-l01", ordre=1, minutes=30,
        titre_de="Meine Geschichte — eine Person vorstellen",
        titre_fr="Mon histoire — présenter une personne",
        objectifs=[
            "Présenter une personne : identité, origine, famille, lieu de vie.",
            "Raconter son parcours avec le Perfekt (haben / sein + Partizip II).",
            "Comprendre et produire des phrases simples sur son histoire.",
            "Poser des questions sur le parcours de quelqu'un.",
        ],
        intro=(
            "Quand on arrive en Allemagne, on doit très souvent raconter sa vie : "
            "à un collègue, à un voisin, à un employeur de l'agence pour l'emploi, "
            "à un professeur de langue. Trois informations reviennent toujours : "
            "d'où je viens, où je vis, ce que j'ai fait. Cette leçon donne les "
            "phrases exactes pour le faire, et revoit le Perfekt — le temps qui "
            "sert à raconter ce qui s'est déjà passé."
        ),
        grammaire=[
            grammaire(
                titre="1. Le Perfekt : le temps de l'expérience racontée",
                texte=(
                    "Le Perfekt exprime une action passée qui est terminée, avec "
                    "un lien vers le présent : **Ich habe in Berlin gewohnt** (j'ai "
                    "vécu à Berlin → j'en parle aujourd'hui). On le forme avec "
                    "**haben** ou **sein** au présent + le Partizip II du verbe, "
                    "placé à la fin.\n\n"
                    "**Quand emploie-t-on sein ?** Avec les verbes de mouvement "
                    "(kommen, fahren, gehen, fliegen, reisen, umziehen) et les "
                    "verbes d'état qui changent (sein, bleiben, werden). Avec "
                    "tous les autres verbes de la vie quotidienne — wohnen, "
                    "arbeiten, lernen, studieren, kennen, machen — on emploie "
                    "**haben**.\n\n"
                    "La question correspondante est **Hast du schon ... ?** / "
                    "**Bist du schon ... ?** La réponse courte garde l'auxiliaire : "
                    "**Ja, ich habe gewohnt.** / **Ja, ich bin gekommen.**"
                ),
                tableau={
                    "entetes": ["Verbe", "Partizip II", "Auxiliaire", "Phrase"],
                    "lignes": [
                        ["wohnen", "gewohnt", "haben",
                         "Ich habe drei Jahre in Berlin gewohnt."],
                        ["lernen", "gelernt", "haben",
                         "Ich habe Deutsch gelernt."],
                        ["arbeiten", "gearbeitet", "haben",
                         "Ich habe in einer Bäckerei gearbeitet."],
                        ["kommen", "gekommen", "sein",
                         "Ich bin 2021 nach Deutschland gekommen."],
                        ["umziehen", "umgezogen", "sein",
                         "Ich bin letzten Monat umgezogen."],
                    ],
                },
                exemples=[
                    ["Ich bin aus Madagaskar nach Hamburg gekommen.",
                     "Je suis venu de Madagascar à Hambourg.", "sein + gekommen"],
                    ["Ich habe drei Jahre in einer WG gewohnt.",
                     "J'ai vécu trois ans dans une colocation.", "haben + gewohnt"],
                    ["Meine Familie hat mir beim Umzug geholfen.",
                     "Ma famille m'a aidé pour le déménagement.", "haben + geholfen"],
                    ["Bist du schon in München gewesen?",
                     "Es-tu déjà allé à Munich ?", "sein + gewesen (was sein)"],
                    ["Ich habe meinen Führerschein in Deutschland gemacht.",
                     "J'ai passé mon permis de conduire en Allemagne.",
                     "machen → hat ... gemacht"],
                ],
                erreurs=[
                    ["Ich habe nach Deutschland gekommen.",
                     "Ich bin nach Deutschland gekommen.",
                     "kommen est un verbe de mouvement : il faut sein."],
                    ["Ich bin Deutsch gelernt.",
                     "Ich habe Deutsch gelernt.",
                     "lernen n'exprime ni mouvement ni changement d'état : haben."],
                ],
                comparaison=(
                    "En français, le passé composé utilise aussi être pour les "
                    "verbes de mouvement : « je suis venu ». La liste allemande "
                    "est plus courte et plus régulière — c'est une bonne nouvelle."
                ),
                conseil=(
                    "Pour retenir l'auxiliaire, posez la question : « est-ce que je "
                    "me déplace ou est-ce que j'arrive à un nouvel état ? » → sein. "
                    "Sinon → haben."
                ),
            ),
            grammaire(
                titre="2. Les quatre questions d'une présentation",
                texte=(
                    "Une présentation A2 tient en quatre réponses : **Woher "
                    "kommst du ?** (d'où viens-tu), **Wo wohnst du ?** (où "
                    "habites-tu), **Was hast du gemacht ?** (qu'as-tu fait), "
                    "**Was machst du jetzt ?** (que fais-tu maintenant). La "
                    "dernière phrase est souvent un projet : **Ich suche eine "
                    "Ausbildung** (je cherche une formation), **Ich lerne Deutsch "
                    "weiter** (je continue d'apprendre l'allemand)."
                ),
                tableau={
                    "entetes": ["Question", "Réponse type", "Point clé"],
                    "lignes": [
                        ["Woher kommst du?", "Ich komme aus Antananarivo.",
                         "aus + ville, sans article"],
                        ["Wo wohnst du?", "Ich wohne in Berlin.", "in + ville"],
                        ["Wie lange schon?", "Ich wohne seit drei Jahren hier.",
                         "seit + durée"],
                        ["Was hast du gemacht?", "Ich habe als Verkäuferin gearbeitet.",
                         "Perfekt + als + métier"],
                    ],
                },
                exemples=[
                    ["Woher kommen Sie? Ich komme aus der Türkei.",
                     "D'où venez-vous ? Je viens de Turquie.",
                     "vouvoiement en contexte administratif"],
                    ["Ich wohne seit 2022 in Köln.",
                     "J'habite à Cologne depuis 2022.", "seit + point de départ"],
                    ["Vorher habe ich in einem Restaurant gearbeitet.",
                     "Avant, je travaillais dans un restaurant.", "vorher = avant"],
                    ["Ich wohne in Berlin, in der Nähe vom Bahnhof.",
                     "J'habite à Berlin, près de la gare.",
                     "in der Nähe von = près de"],
                    ["Meine Familie ist groß: ich habe zwei Brüder und eine Schwester.",
                     "Ma famille est grande : j'ai deux frères et une sœur.",
                     "énumérer sans article"],
                ],
                erreurs=[
                    ["Ich wohne seit drei Jahre hier.",
                     "Ich wohne seit drei Jahren hier.",
                     "seit + durées pluriel : drei Jahren."],
                ],
                conseil="Apprenez les quatre réponses comme un bloc ; elles servent partout.",
            ),
        ],
        vocabulaire=[
            mot("der Vater (die Väter)", "le père", "Mein Vater kommt aus Algerien.",
                "Mon père vient d'Algérie."),
            mot("die Mutter (die Mütter)", "la mère",
                "Meine Mutter arbeitet in einem Krankenhaus.",
                "Ma mère travaille dans un hôpital."),
            mot("die Familie (die Familien)", "la famille",
                "Meine Familie wohnt in Leipzig.", "Ma famille habite à Leipzig."),
            mot("das Kind (die Kinder)", "l'enfant",
                "Mein Kind geht schon in die Schule.",
                "Mon enfant va déjà à l'école."),
            mot("die Verwandten", "les proches, la famille élargie",
                "Meine Verwandten wohnen in München.",
                "Mes proches habitent à Munich."),
            mot("die Heimat", "le pays natal", "Meine Heimat ist Madagaskar.",
                "Mon pays natal est Madagascar."),
            mot("das Land (die Länder)", "le pays",
                "Deutschland ist ein Land in Europa.", "L'Allemagne est un pays d'Europe."),
            mot("die Stadt (die Städte)", "la ville",
                "Hamburg ist eine große Stadt.", "Hambourg est une grande ville."),
            mot("der Sprachkurs (die Sprachkurse)", "le cours de langue",
                "Ich gehe in einen Sprachkurs.", "Je vais à un cours de langue."),
            mot("die Erfahrung (die Erfahrungen)", "l'expérience",
                "Ich habe gute Erfahrungen gemacht.",
                "J'ai fait de bonnes expériences."),
            mot("das Ziel (die Ziele)", "l'objectif",
                "Mein Ziel ist die Ausbildung.", "Mon objectif est la formation."),
            mot("die Ausbildung (die Ausbildungen)", "la formation",
                "Ich suche eine Ausbildung als Krankenpfleger.",
                "Je cherche une formation d'infirmier."),
            mot("der Beruf (die Berufe)", "le métier",
                "Was ist dein Beruf?", "Quel est ton métier ?"),
            mot("der Umzug (die Umzüge)", "le déménagement",
                "Der Umzug war anstrengend.", "Le déménagement a été fatigant."),
            mot("erzählen", "raconter", "Erzähl mir von deiner Heimat.",
                "Raconte-moi ton pays natal."),
        ],
        dialogues=[
            dialogue(
                titre="Beim Sprachkurs — das erste Kennenlernen",
                presentation=(
                    "Amina et Jonas se rencontrent au début d'un cours d'allemand. "
                    "Ils se tutoient, comme le propose le professeur."
                ),
                situation="Une salle de cours, lundi matin. Niveau A2.",
                lignes=[
                    ("Jonas", "Hallo, ich bin Jonas. Und du?",
                     "Bonjour, je suis Jonas. Et toi ?"),
                    ("Amina", "Ich heiße Amina. Woher kommst du?",
                     "Je m'appelle Amina. D'où viens-tu ?"),
                    ("Jonas", "Ich komme aus der Türkei, aus einer Stadt in der Nähe von Istanbul. Und du?",
                     "Je viens de Turquie, d'une ville près d'Istanbul. Et toi ?"),
                    ("Amina", "Ich bin aus Madagaskar, aber ich wohne seit vier Jahren in Berlin.",
                     "Je viens de Madagascar, mais je vis à Berlin depuis quatre ans."),
                    ("Jonas", "Bist du schon in Deutschland gewesen, bevor du nach Berlin gegangen bist?",
                     "Es-tu déjà allée en Allemagne avant d'aller à Berlin ?"),
                    ("Amina", "Nein, ich bin direkt nach Berlin gekommen. Ich habe erst hier Deutsch gelernt.",
                     "Non, je suis venue directement à Berlin. C'est ici seulement que j'ai appris l'allemand."),
                    ("Jonas", "Und was hast du vorher gemacht?",
                     "Et qu'est-ce que tu faisais avant ?"),
                    ("Amina", "Ich habe als Verkäuferin gearbeitet. Und du?",
                     "J'ai travaillé comme vendeuse. Et toi ?"),
                    ("Jonas", "Ich habe eine Ausbildung als Koch gemacht. Jetzt suche ich Arbeit.",
                     "J'ai fait une formation de cuisinier. Maintenant je cherche du travail."),
                    ("Amina", "Viel Glück! Übung macht den Meister.",
                     "Bonne chance ! C'est en forgeant qu'on devient forgeron."),
                ],
                explications=[
                    {"expression": "Woher kommst du ?", "sens": "d'où viens-tu ?",
                     "note": "aus + ville ou pays, sans article pour les villes."},
                    {"expression": "Ich wohne seit vier Jahren hier.",
                     "sens": "je vis ici depuis quatre ans",
                     "note": "seit + durée ; le verbe reste au présent en allemand."},
                    {"expression": "Übung macht den Meister.",
                     "sens": "c'est en forgeant qu'on devient forgeron",
                     "note": "proverbe de encouragement, très utilisé en cours."},
                ],
                prononciation=[
                    {"son": "eu", "explication": "comme « eu » français de « peu », mais plus long.",
                     "exemples": ["neun", "heute", "Deutschland"]},
                ],
            ),
            dialogue(
                titre="Im Café — meine Geschichte erzählen",
                presentation=(
                    "Amina raconte son parcours à sa voisine, Frau Schneider, qui "
                    "vouvoye par politesse."
                ),
                situation="Un café du quartier, un samedi après-midi.",
                lignes=[
                    ("Frau Schneider", "Guten Tag, Sie sind Amina, nicht wahr? Ich bin Frau Schneider, aus dem dritten Stock.",
                     "Bonjour, vous êtes Amina, n'est-ce pas ? Je suis Mme Schneider, du troisième étage."),
                    ("Amina", "Guten Tag, Frau Schneider. Ja, das bin ich.",
                     "Bonjour, Mme Schneider. Oui, c'est moi."),
                    ("Frau Schneider", "Ich höre oft Ihre Stimme im Treppenhaus. Erzählen Sie mir doch etwas von Ihrer Familie.",
                     "J'entends souvent votre voix dans l'escalier. Racontez-moi un peu votre famille."),
                    ("Amina", "Meine Familie wohnt noch in Madagaskar. Mein Vater ist Bäcker, meine Mutter arbeitet in einer Schule.",
                     "Ma famille vit encore à Madagascar. Mon père est boulanger, ma mère travaille dans une école."),
                    ("Frau Schneider", "Wann sind Sie nach Deutschland gekommen?",
                     "Quand êtes-vous venue en Allemagne ?"),
                    ("Amina", "Ich bin 2022 gekommen, zuerst nach Leipzig. Dort habe ich einen Sprachkurs gemacht.",
                     "Je suis venue en 2022, d'abord à Leipzig. Là-bas, j'ai suivi un cours de langue."),
                    ("Frau Schneider", "Und warum sind Sie nach Berlin umgezogen?",
                     "Et pourquoi avez-vous déménagé à Berlin ?"),
                    ("Amina", "Ich habe hier eine Stelle als Verkäuferin gefunden. Mein Ziel ist eine Ausbildung als Medizinische Fachangestellte.",
                     "J'ai trouvé un poste de vendeuse ici. Mon objectif est une formation d'assistante médico-technique."),
                    ("Frau Schneider", "Das ist ein schönes Ziel. Viel Erfolg, Amina!",
                     "C'est un beau objectif. Bonne réussite, Amina !"),
                    ("Amina", "Danke, Frau Schneider. Vielleicht trinken wir bald zusammen einen Kaffee.",
                     "Merci, Mme Schneider. On prendra peut-être bientôt un café ensemble."),
                ],
                explications=[
                    {"expression": "nicht wahr ?", "sens": "n'est-ce pas ?",
                     "note": "formule de politesse pour confirmer une information."},
                    {"expression": "zuerst … dann …",
                     "sens": "d'abord … ensuite …",
                     "note": "pour ordonner un récit."},
                    {"expression": "Das ist ein schönes Ziel.",
                     "sens": "c'est un beau but",
                     "note": "féliciter sans exagérer."},
                ],
                prononciation=[
                    {"son": "ch dur (ach)", "explication": "racler doucement le fond de la gorge, comme dans « Bach ».",
                     "exemples": ["ich", "nicht", "Sprache"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "z", "explication": "se prononce « ts », pas « z ».",
             "exemples": ["zuerst", "Ziel", "zwei"]},
            {"son": "v", "explication": "dans « von », « Vorname » : comme le « f » français.",
             "exemples": ["von", "vorher", "Vater"]},
            {"son": "st", "explication": "au début d'un mot, « st » se prononce « sht ».",
             "exemples": ["Stock", "Stadt", "Stelle"]},
        ],
        erreurs=[
            ["Ich bin 2022 nach Berlin gegangen.",
             "Ich bin 2022 nach Berlin gekommen.",
             "gehen ne convient pas pour un départ vers un lieu ; on dit kommen."],
            ["Meine Familie wohnt seit vier Jahre.",
             "Meine Familie wohnt seit vier Jahren.",
             "après seit, la durée est au datif : Jahren."],
        ],
        resume=(
            "Présenter une personne, c'est répondre à quatre questions : d'où elle "
            "vient, où elle vit, ce qu'elle a fait, ce qu'elle fait maintenant. Le "
            "Perfekt (haben/sein + Partizip II) raconte ce qui s'est passé ; sein "
            "pour les mouvements et les changements d'état, haben pour le reste. "
            "Les présentations se font au tutoiement entre pairs, au vouvoiement "
            "avec un adulte inconnu ou un supérieur."
        ),
        essentiel=[
            "Perfekt : haben/sein + Partizip II, à la fin de la phrase.",
            "sein pour kommen, fahren, gehen, fliegen, umziehen, sein, bleiben, werden.",
            "Quatre questions : Woher ? Wo ? Seit wann ? Was hast du gemacht ?",
            "aus + pays/ville ; in + ville ; seit + durée.",
            "Formules : Erzähl mir von deiner Heimat. / Viel Glück!",
        ],
        expressions=[
            "Erzähl mir von deiner Heimat. — Raconte-moi ton pays natal.",
            "Ich wohne seit drei Jahren hier. — J'habite ici depuis trois ans.",
            "Was hast du vorher gemacht ? — Que faisais-tu avant ?",
            "Mein Ziel ist eine Ausbildung. — Mon objectif est une formation.",
            "Viel Glück / Viel Erfolg ! — Bonne chance / bonne réussite !",
            "Übung macht den Meister. — C'est en forgeant qu'on devient forgeron.",
        ],
    ),
    # =====================================================================
    # L02 — Raconter ses expériences en Allemagne
    # =====================================================================
    lecon(
        cle=f"{CLE}-l02", ordre=2, minutes=30,
        titre_de="Meine Erfahrungen in Deutschland",
        titre_fr="Mes expériences en Allemagne",
        objectifs=[
            "Former le Partizip II des verbes courants.",
            "Distinguer les participes avec et sans ge-.",
            "Raconter trois expériences de la vie en Allemagne.",
            "Comprendre un récit au Perfekt.",
        ],
        intro=(
            "En Allemagne, on apprend très vite à raconter ses premières "
            "expériences : le premier jour de cours, le premier emploi, le premier "
            "appartement. Pour cela, le Perfekt est indispensable, et le piège "
            "classique est le **ge-** du participe : pourquoi « gearbeitet » mais "
            "« besucht » ? Cette leçon donne la règle exacte, avec les verbes qui "
            "servent tous les jours dans un parcours d'installation."
        ),
        grammaire=[
            grammaire(
                titre="1. Partizipien ohne ge- : les cinq familles",
                texte=(
                    "La plupart des verbes forment leur participe avec **ge-** au "
                    "milieu : arbeiten → gearbeitet, lernen → gelernt, wohnen → "
                    "gewohnt. Mais cinq familles n'ont **pas** de ge-.\n\n"
                    "**1. Les verbes en -ieren** : studieren → studiert, "
                    "telefonieren → telefoniert, markieren → markiert.\n\n"
                    "**2. Les verbes à préfixe non séparable** (be-, ge-, er-, "
                    "ver-, zer-, ent-, emp-, miss-) : besuchen → besucht, "
                    "verstehen → verstanden, arbeiten → gearbeitet (attention : "
                    "arbeiten est régulier avec ge-), besuchen, verkaufen → "
                    "verkauft, erhalten → erhalten, entscheiden → entschieden.\n\n"
                    "**3. Les verbes modaux** employés avec un infinitif : Ich "
                    "habe Deutsch lernen müssen (et non « gemüsst » dans la "
                    "langue courante).\n\n"
                    "**4. Les verbes qui ont déjà un préfixe séparable** : le "
                    "ge- est « mangé » par le préfixe : aufstehen → aufgestanden, "
                    "mitbringen → mitgebracht (ici le ge- existe, mais il est "
                    "intégré au préfixe).\n\n"
                    "**5. Les verbes irréguliers** à apprendre par cœur : sehen "
                    "→ gesehen, schreiben → geschrieben, essen → gegessen, nehmen "
                    "→ genommen."
                ),
                tableau={
                    "entetes": ["Verbe", "Partizip II", "ge- ?", "Exemple"],
                    "lignes": [
                        ["arbeiten", "gearbeitet", "oui",
                         "Ich habe in einer Bäckerei gearbeitet."],
                        ["studieren", "studiert", "non",
                         "Ich habe in Leipzig studiert."],
                        ["besuchen", "besucht", "non",
                         "Ich habe einen Sprachkurs besucht."],
                        ["verstehen", "verstanden", "non",
                         "Ich habe den Lehrer gut verstanden."],
                        ["verkaufen", "verkauft", "non",
                         "Ich habe mein Fahrrad verkauft."],
                        ["aufstehen", "aufgestanden", "intégré",
                         "Ich bin um sechs Uhr aufgestanden."],
                        ["sehen", "gesehen", "oui",
                         "Ich habe den Dom gesehen."],
                    ],
                },
                exemples=[
                    ["Ich habe an einem Integrationskurs teilgenommen.",
                     "J'ai participé à un cours d'intégration.", "teilgenommen, sans ge-"],
                    ["Ich habe meine Papiere bei der Ausländerbehörde abgeholt.",
                     "J'ai récupéré mes documents au service des étrangers.",
                     "abgeholt, sans ge-"],
                    ["Ich habe meine Wohnung online gefunden.",
                     "J'ai trouvé mon appartement en ligne.", "gefunden"],
                    ["Mein Kollege hat mir geholfen.",
                     "Mon collègue m'a aidé.", "geholfen, irrégulier"],
                    ["Ich habe meine Familie in der Heimat angerufen.",
                     "J'ai téléphoné à ma famille au pays.", "angerufen, sans ge-"],
                ],
                erreurs=[
                    ["Ich habe den Kurs besuchen müssen.",
                     "Ich habe den Kurs besuchen müssen.",
                     "forme correcte ; « gemüsst » n'existe presque pas."],
                    ["Ich habe in Deutschland studiertet.",
                     "Ich habe in Deutschland studiert.",
                     "un verbe en -ieren ne prend jamais de ge-."],
                    ["Ich bin nach Hause aufgestanden gekommen.",
                     "Ich bin um sechs Uhr aufgestanden.",
                     "ne pas cumuler les participes : choisissez l'action principale."],
                ],
                comparaison=(
                    "En français, le passé composé ajoute une terminaison "
                    "différente (« -é, -i, -u ») et l'auxiliaire être pour les "
                    "mouvements. L'allemand, lui, ajoute presque toujours ge-… "
                    "sauf pour cinq familles. La liste est courte, et les verbes "
                    "qui posent problème sont les plus fréquents."
                ),
                conseil=(
                    "Écrivez vos dix verbes de la semaine dans un tableau à deux "
                    "colonnes « avec ge- / sans ge- ». Relisez-le avant de "
                    "raconter votre journée."
                ),
            ),
            grammaire(
                titre="2. Raconter trois expériences : la structure du récit",
                texte=(
                    "Un récit A2 suit un ordre simple : **zuerst** (d'abord), "
                    "**dann** (ensuite), **schließlich** (finalement), **heute** "
                    "(aujourd'hui). On commence souvent par un repère de temps : "
                    "**Als ich nach Berlin gekommen bin, ...** (quand je suis "
                    "arrivée à Berlin), ou **Am ersten Tag** (le premier jour).\n\n"
                    "Le verbe conjugué reste en position 2 ; le participe est à la "
                    "fin : **Ich habe am ersten Tag meinen Ausweis verloren.** "
                    "Quand le récit commence par une proposition temporelle, le "
                    "verbe conjugué suit immédiatement la virgule et le sujet "
                    "passe après lui : **Als ich ankam, war ich sehr nervös.**"
                ),
                tableau={
                    "entetes": ["Marqueur", "Traduction", "Exemple"],
                    "lignes": [
                        ["zuerst", "d'abord", "Zuerst habe ich einen Kurs besucht."],
                        ["dann", "ensuite", "Dann habe ich eine Wohnung gesucht."],
                        ["schließlich", "finalement",
                         "Schließlich habe ich eine Stelle gefunden."],
                        ["am ersten Tag", "le premier jour",
                         "Am ersten Tag war alles neu."],
                        ["heute", "aujourd'hui", "Heute wohne ich in Berlin."],
                    ],
                },
                exemples=[
                    ["Als ich nach Berlin gekommen bin, habe ich bei einer Freundin gewohnt.",
                     "Quand je suis arrivée à Berlin, j'ai vécu chez une amie.",
                     "subordonnée + proposition principale"],
                    ["Am ersten Tag habe ich mich verlaufen.",
                     "Le premier jour, je me suis perdu(e).", "sich verlaufen, réflexif"],
                    ["Dann habe ich meine Papiere registriert.",
                     "Ensuite, j'ai enregistré mes documents.", "registrieren → registriert"],
                    ["Schließlich habe ich meine eigene Wohnung gefunden.",
                     "Finalement, j'ai trouvé mon propre appartement.", "schließlich"],
                    ["Am ersten Tag habe ich meine Nachbarin kennengelernt.",
                     "Le premier jour, j'ai rencontré ma voisine.",
                     "kennenlernen → kennengelernt"],
                ],
                erreurs=[
                    ["Als ich nach Berlin gekommen bin, ich habe bei einer Freundin gewohnt.",
                     "Als ich nach Berlin gekommen bin, habe ich bei einer Freundin gewohnt.",
                     "après une subordonnée, le verbe conjugué passe en tête."],
                ],
                conseil="Racontez toujours vos expériences dans l'ordre chronologique : c'est plus facile à comprendre.",
            ),
        ],
        vocabulaire=[
            mot("das Papier (die Papiere)", "le document",
                "Ich habe meine Papiere verloren.", "J'ai perdu mes documents."),
            mot("der Ausweis (die Ausweise)", "la pièce d'identité",
                "Der Ausweis ist abgelaufen.", "La pièce d'identité est périmée."),
            mot("die Ausländerbehörde (die Ausländerbehörden)", "le service des étrangers",
                "Ich war bei der Ausländerbehörde.", "Je suis allé au service des étrangers."),
            mot("der Integrationskurs (die Integrationskurse)", "le cours d'intégration",
                "Ich mache einen Integrationskurs.", "Je suis un cours d'intégration."),
            mot("der Behörde (die Behörden)", "l'administration",
                "Die Behörde ist am Dienstag geöffnet.", "L'administration est ouverte mardi."),
            mot("der Antrag (die Anträge)", "la demande, la requête",
                "Ich habe einen Antrag gestellt.", "J'ai déposé une demande."),
            mot("die Wohnung (die Wohnungen)", "l'appartement",
                "Ich habe eine Wohnung gefunden.", "J'ai trouvé un appartement."),
            mot("die Stelle (die Stellen)", "le poste, l'emploi",
                "Ich suche eine Stelle.", "Je cherche un emploi."),
            mot("der erste Tag", "le premier jour", "Am ersten Tag war alles neu.",
                "Le premier jour, tout était nouveau."),
            mot("die Reise (die Reisen)", "le voyage", "Die Reise war lang.",
                "Le voyage a été long."),
            mot("teilnehmen an + Dativ", "participer à",
                "Ich nehme an einem Kurs teil.", "Je participe à un cours."),
            mot("sich verlaufen", "se perdre", "Ich habe mich verlaufen.",
                "Je me suis perdu."),
            mot("ablegen", "déposer, passer (un document)",
                "Ich habe einen Antrag abgelegt.", "J'ai déposé une demande."),
            mot("abholen", "récupérer", "Ich hole meine Papiere ab.",
                "Je récupère mes documents."),
            mot("registrieren", "enregistrer", "Man muss sich registrieren.",
                "Il faut s'enregistrer."),
        ],
        dialogues=[
            dialogue(
                titre="Am ersten Tag in Berlin",
                presentation=(
                    "Amina raconte sa première semaine à Berlin à son amie Leila, "
                    "qui vient d'arriver."
                ),
                situation="Un café, deux semaines après l'arrivée de Leila.",
                lignes=[
                    ("Leila", "Erzähl mir, wie dein erster Tag in Berlin war.",
                     "Raconte-moi comment s'est passé ton premier jour à Berlin."),
                    ("Amina", "Am ersten Tag habe ich mich sofort verlaufen.",
                     "Le premier jour, je me suis tout de suite perdue."),
                    ("Leila", "Wirklich? Und was hast du dann gemacht?",
                     "Vraiment ? Et qu'as-tu fait ensuite ?"),
                    ("Amina", "Ich habe einen Passanten gefragt. Er hat mir alles gezeigt.",
                     "J'ai demandé à un passant. Il m'a tout montré."),
                    ("Leila", "Hast du deine Papiere schon?",
                     "As-tu déjà tes documents ?"),
                    ("Amina", "Ja, ich habe sie bei der Ausländerbehörde abgeholt. Das war ein langer Weg.",
                     "Oui, je les ai récupérés au service des étrangers. Ça a été long."),
                    ("Leila", "Und hast du schon eine Wohnung?",
                     "Et as-tu déjà un appartement ?"),
                    ("Amina", "Ich habe erst bei einer Freundin gewohnt, dann habe ich eine kleine Wohnung gefunden.",
                     "J'ai d'abord vécu chez une amie, ensuite j'ai trouvé un petit appartement."),
                    ("Leila", "Das ist schön. Ich bin ein bisschen nervös.",
                     "C'est bien. Je suis un peu nerveuse."),
                    ("Amina", "Keine Sorge. Alles wird gut. Übung macht den Meister.",
                     "Ne t'inquiète pas. Tout ira bien. C'est en forgeant qu'on devient forgeron."),
                ],
                explications=[
                    {"expression": "sich verlaufen", "sens": "se perdre",
                     "note": "verbe réflexif : ich habe mich verlaufen."},
                    {"expression": "Keine Sorge.", "sens": "ne t'inquiète pas",
                     "note": "formule de réconfort très courante."},
                ],
                prononciation=[
                    {"son": "ig", "explication": "devant une consonne, « ig » se prononce souvent « ich ».",
                     "exemples": ["ein bisschen", "wenig", "fürchten"]},
                ],
            ),
            dialogue(
                titre="Ein Erfolg erzählen",
                presentation=(
                    "Jonas raconte à son professeur comment il a obtenu sa première "
                    "place de formation."
                ),
                situation="Fin de cours, un mardi soir.",
                lignes=[
                    ("Herr Braun", "Jonas, ich habe gehört, du hast eine Ausbildung gefunden. Erzähl doch!",
                     "Jonas, j'ai entendu dire que tu as trouvé une formation. Raconte donc !"),
                    ("Jonas", "Ja, Herr Braun. Ich habe mich bei drei Betrieben beworben.",
                     "Oui, Herr Braun. J'ai postulé dans trois entreprises."),
                    ("Herr Braun", "Und wie war das Gespräch?",
                     "Et comment s'est passé l'entretien ?"),
                    ("Jonas", "Zuerst war ich nervös. Dann habe ich meine Erfahrung erzählt — drei Jahre als Koch.",
                     "Au début, j'étais nerveux. Ensuite, j'ai raconté mon expérience — trois ans comme cuisinier."),
                    ("Herr Braun", "Hast du Fragen gestellt?",
                     "As-tu posé des questions ?"),
                    ("Jonas", "Ja, ich habe gefragt, wie die Arbeitszeiten sind und ob es eine Ausbildung mit Abendveranstaltungen gibt.",
                     "Oui, j'ai demandé comment étaient les horaires et s'il y a une formation avec des cours du soir."),
                    ("Herr Braun", "Das war gut. Und wann fängst du an?",
                     "C'était bien. Et quand commences-tu ?"),
                    ("Jonas", "Ich fange im August an. Ich bin sehr glücklich.",
                     "Je commence en août. Je suis très content."),
                    ("Herr Braun", "Herzlichen Glückwunsch! Du hast es gut gemacht.",
                     "Toutes nos félicitations ! Tu as bien fait."),
                ],
                explications=[
                    {"expression": "sich bewerben bei + Dat", "sens": "postuler chez",
                     "note": "ich habe mich bei drei Betrieben beworben."},
                    {"expression": "Herzlichen Glückwunsch!", "sens": "félicitations !",
                     "note": "formule forte, pour un vrai succès."},
                    {"expression": "anfangen", "sens": "commencer", "note": "ich fange im August an."},
                ],
                prononciation=[
                    {"son": "ö", "explication": "lèvres arrondies, comme « eu » mais plus fermé.",
                     "exemples": ["glücklich", "schön", "können"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "äu", "explication": "comme « oi » francique : « oy » arrondi.",
             "exemples": ["häufig", "auf", "schauen"]},
            {"son": "ch doux (ich)", "explication": "souffler doucement derrière les dents.",
             "exemples": ["ich", "mich", "Recht"]},
        ],
        erreurs=[
            ["Ich habe meinen Ausweis verlieren.",
             "Ich habe meinen Ausweis verloren.",
             "verlieren → verloren (irrégulier, sans ge-)."],
            ["Ich habe an einem Kurs teilgenommenet.",
             "Ich habe an einem Kurs teilgenommen.",
             "teilnehmen est irrégulier : kein -et final."],
        ],
        resume=(
            "Le Perfekt raconte vos expériences en Allemagne. La plupart des "
            "verbes prennent ge- au participe (gearbeitet, gelernt), sauf les "
            "verbes en -ieren, les verbes à préfixe non séparable (besucht, "
            "verstanden, verkauft), les modaux employés avec un infinitif et les "
            "irréguliers à apprendre par cœur. Un récit se structure avec zuerst, "
            "dann, schließlich et un repère de temps."
        ),
        essentiel=[
            "Partizipien ohne ge- : -ieren, be-/ver-/er-/ent-/zer-, modaux, irréguliers.",
            "Structure du récit : zuerst, dann, schließlich, heute.",
            "Subordonnée temporelle : le verbe conjugué passe en tête.",
            "Vocabulaire clé : die Papiere, die Behörde, der Antrag, die Stelle.",
        ],
        expressions=[
            "Erzähl mir, wie ... — Raconte-moi comment ...",
            "Am ersten Tag … — Le premier jour …",
            "Ich habe mich verlaufen. — Je me suis perdu.",
            "Keine Sorge. — Ne t'inquiète pas.",
            "Herzlichen Glückwunsch! — Félicitations !",
        ],
    ),
    # =====================================================================
    # L03 — Apprendre une langue : conseils et objectifs
    # =====================================================================
    lecon(
        cle=f"{CLE}-l03", ordre=3, minutes=30,
        titre_de="Sprachen lernen — Ziele und Lerntipps",
        titre_fr="Apprendre une langue — objectifs et conseils",
        objectifs=[
            "Décliner les possessifs mein / dein / sein / ihr / unser / euer.",
            "Donner un conseil pour apprendre une langue.",
            "Expliquer ses objectifs linguistiques.",
            "Comprendre et formuler un projet d'apprentissage.",
        ],
        intro=(
            "À un niveau A2, on commence à échanger des conseils : comment "
            "apprendre du vocabulaire, comment surmonter la peur de parler, comment "
            "organiser son apprentissage. Il faut pour cela savoir dire à qui "
            "appartient une chose (**mein Buch, dein Tipp, sein Ziel**) et "
            "employer les tournures de conseil. Cette leçon rassemble le "
            "vocabulaire de l'apprentissage et les possessifs."
        ),
        grammaire=[
            grammaire(
                titre="1. Possessivartikel : la déclinaison complète",
                texte=(
                    "Le possessif s'accorde avec l'objet possédé, pas avec le "
                    "possesseur : **mein Buch** (das Buch), **meine Tasche** (die "
                    "Tasche), **mein Ziel**. Puis il suit la déclinaison de "
                    "l'article indéfini, en ajoutant les terminaisons.\n\n"
                    "Au nominatif : mein / mein / meine ; dein / dein / deine ; "
                    "sein / sein / seine ; ihr / ihr / ihre ; unser / unser / "
                    "unsere ; euer / euer / eure.\n\n"
                    "À l'accusatif, le masculin change : **meinen** Vater, "
                    "**deinen** Bruder, **seinen** Sohn. Au datif, toutes les "
                    "formes prennent -en : meinem, meiner, meinem."
                ),
                tableau={
                    "entetes": ["", "masc.", "fém.", "neutre"],
                    "lignes": [
                        ["Nominatif", "mein", "meine", "mein"],
                        ["Accusatif", "meinen", "meine", "mein"],
                        ["Datif", "meinem", "meiner", "meinem"],
                    ],
                },
                exemples=[
                    ["Mein Ziel ist es, fließend Deutsch zu sprechen.",
                     "Mon objectif est de parler couramment allemand.", "datif neutre ? non : Ziel est neutre, nominatif → mein"],
                    ["Ich lese mein Buch jeden Tag.",
                     "Je lis mon livre tous les jours.", "accusatif neutre : mein"],
                    ["Ich helfe meinem Bruder beim Deutschlernen.",
                     "J'aide mon frère à apprendre l'allemand.", "datif masculin : meinem"],
                    ["Deine Idee ist gut.", "Ton idée est bonne.", "nominatif féminin : deine"],
                    ["Wir freuen uns auf unsere Prüfung.",
                     "Nous nous réjouissons de notre examen.", "accusatif féminin : unsere"],
                ],
                erreurs=[
                    ["Ich lese meine Buch.",
                     "Ich lese mein Buch.",
                     "Buch est neutre : accusatif neutre = mein, sans -e."],
                    ["Ich helfe mein Bruder.",
                     "Ich helfe meinem Bruder.",
                     "helfen + datif : meinem."],
                    ["Das ist mein Idee.",
                     "Das ist meine Idee.",
                     "Idee est féminin : nominatif féminin = meine."],
                ],
                comparaison=(
                    "En français, le possessif s'accorde avec l'objet (« mon "
                    "livre », « ma maison »). L'allemand fait pareil, mais il "
                    "porte en plus la marque du cas : mein / meinen / meinem. "
                    "C'est exactement le système de l'article indéfini, ce qui "
                    "simplifie l'apprentissage."
                ),
                conseil=(
                    "Mémorisez la ligne « nominatif / accusatif / datif » avec "
                    "l'exemple : mein Ziel — ich habe mein Ziel — ich arbeite an "
                    "meinem Ziel."
                ),
            ),
            grammaire(
                titre="2. Donner un conseil et formuler un objectif",
                texte=(
                    "Au A2, trois tournures suffisent pour le conseil et le projet. "
                    "**Du solltest …** (tu devrais) exprime un conseil doux ; "
                    "**Ich rate dir, …** (je te conseille de) est plus direct ; "
                    "**Mein Ziel ist, … zu + infinitif** formule un objectif.\n\n"
                    "Pour le projet, on emploie souvent **Ich möchte gern …** ou "
                    "**Ich plane, … zu …**. Attention : l'infinitif avec **zu** se "
                    "place à la fin, dans un seul bloc, sans virgule : **Ich "
                    "plane, nächstes Jahr eine Ausbildung zu machen.**\n\n"
                    "Pour demander un conseil : **Kannst du mir einen Tipp "
                    "geben ?** / **Was soll ich tun ?**"
                ),
                tableau={
                    "entetes": ["Intention", "Tournure", "Exemple"],
                    "lignes": [
                        ["conseiller", "Du solltest …",
                         "Du solltest jeden Tag zehn Wörter lernen."],
                        ["conseiller (direct)", "Ich rate dir, … zu …",
                         "Ich rate dir, mehr zu hören."],
                        ["objectif", "Mein Ziel ist, … zu …",
                         "Mein Ziel ist, B1 zu erreichen."],
                        ["projet", "Ich plane, … zu …",
                         "Ich plane, im Sommer einen Kurs zu machen."],
                        ["demander conseil", "Kannst du mir einen Tipp geben?",
                         "Kannst du mir einen Tipp geben?"],
                    ],
                },
                exemples=[
                    ["Du solltest nicht alles übersetzen.",
                     "Tu ne devrais pas tout traduire.", "conseil négatif"],
                    ["Ich rate dir, jeden Tag zu sprechen.",
                     "Je te conseille de parler tous les jours.", "raten + zu"],
                    ["Mein Ziel ist, in einem deutschen Betrieb zu arbeiten.",
                     "Mon objectif est de travailler dans une entreprise allemande.",
                     "objectif avec zu + infinitif"],
                    ["Ich plane, im Herbst eine Prüfung zu machen.",
                     "Je prévois de passer un examen en automne.", "planen + zu"],
                    ["Was soll ich tun, wenn ich ein Wort nicht verstehe?",
                     "Que dois-je faire si je ne comprends pas un mot ?", "question de conseil"],
                ],
                erreurs=[
                    ["Mein Ziel ist, ich will B1 erreichen.",
                     "Mein Ziel ist, B1 zu erreichen.",
                     "après « ist, » on emploie l'infinitif avec zu, pas une proposition."],
                    ["Ich plane, mache im Sommer einen Kurs.",
                     "Ich plane, im Sommer einen Kurs zu machen.",
                     "planen + zu + infinitif à la fin."],
                ],
                conseil=(
                    "Commencez par « Du solltest … » et « Mein Ziel ist, … zu … » : "
                    "ces deux phrases couvrent 80 % des besoins."
                ),
            ),
        ],
        vocabulaire=[
            mot("das Vokabular (die Vokabularien / der Wortschatz)", "le vocabulaire",
                "Ich lerne jeden Tag Vokabeln.", "J'apprends du vocabulaire tous les jours."),
            mot("der Tipp (die Tipps)", "le conseil, l'astuce",
                "Kannst du mir einen Tipp geben?", "Peux-tu me donner un conseil ?"),
            mot("die Methode (die Methoden)", "la méthode",
                "Meine Methode ist einfach.", "Ma méthode est simple."),
            mot("der Fortschritt (die Fortschritte)", "le progrès",
                "Ich mache Fortschritte.", "Je fais des progrès."),
            mot("die Prüfung (die Prüfungen)", "l'examen",
                "Ich bereite mich auf die Prüfung vor.", "Je me prépare à l'examen."),
            mot("der Fehler (die Fehler)", "l'erreur", "Fehler sind normal.",
                "Les erreurs sont normales."),
            mot("die Aussprache", "la prononciation",
                "Meine Aussprache ist besser geworden.", "Ma prononciation s'est améliorée."),
            mot("der Sprachtipp", "le conseil de langue", "Ein Sprachtipp: oft wiederholen.",
                "Un conseil de langue : répéter souvent."),
            mot("der Wortschatz (die Wortschätze)", "le lexique", "Mein Wortschatz ist größer.",
                "Mon lexique s'est enrichi."),
            mot("die Übung (die Übungen)", "l'exercice", "Die Übung war leicht.",
                "L'exercice était facile."),
            mot("lernen", "apprendre", "Ich lerne Deutsch.", "J'apprends l'allemand."),
            mot("wiederholen", "répéter", "Wiederholen hilft.", "Répéter aide."),
            mot("üben", "entraîner, pratiquer", "Ich übe jeden Tag.", "Je m'entraîne tous les jours."),
            mot("verstehen", "comprendre", "Ich verstehe den Text.", "Je comprends le texte."),
            mot("sprechen", "parler", "Ich spreche langsam.", "Je parle lentement."),
            mot("raten", "conseiller", "Ich rate dir, mehr zu lesen.",
                "Je te conseille de lire plus."),
        ],
        dialogues=[
            dialogue(
                titre="Lerntipps geben",
                presentation=(
                    "Amina aide Leila, qui vient d'arriver, à organiser son "
                    "apprentissage de l'allemand."
                ),
                situation="Dans la bibliothèque du quartier, un mercredi après-midi.",
                lignes=[
                    ("Leila", "Amina, ich lerne schon zwei Monate Deutsch, aber ich verstehe noch nicht viel.",
                     "Amina, j'apprends l'allemand depuis deux mois, mais je ne comprends pas encore grand-chose."),
                    ("Amina", "Das ist normal. Was ist dein Ziel?",
                     "C'est normal. Quel est ton objectif ?"),
                    ("Leila", "Mein Ziel ist, in sechs Monaten B1 zu machen.",
                     "Mon objectif est d'atteindre le B1 en six mois."),
                    ("Amina", "Das ist ein gutes Ziel. Du solltest jeden Tag zehn Wörter lernen.",
                     "C'est un bon objectif. Tu devrais apprendre dix mots par jour."),
                    ("Leila", "Zehn? Das ist nicht viel.",
                     "Dix ? Ce n'est pas beaucoup."),
                    ("Amina", "Zehn Wörter jeden Tag sind zweihundert Wörter im Monat. Und ich rate dir, jeden Tag fünf Minuten zu hören.",
                     "Dix mots par jour, c'est deux cents mots par mois. Et je te conseille d'écouter cinq minutes par jour."),
                    ("Leila", "Was soll ich hören?",
                     "Que dois-je écouter ?"),
                    ("Amina", "Hör dir einfache Nachrichten an. Lies danach deinen eigenen Text.",
                     "Écoute des nouvelles simples. Ensuite lis ton propre texte."),
                    ("Leila", "Danke, Amina. Du hast mir wirklich geholfen.",
                     "Merci, Amina. Tu m'as vraiment aidée."),
                    ("Amina", "Gern geschehen. Übung macht den Meister!",
                     "Avec plaisir. C'est en forgeant qu'on devient forgeron !"),
                ],
                explications=[
                    {"expression": "Gern geschehen.", "sens": "avec plaisir, de rien",
                     "note": "réponse à merci, très polie."},
                    {"expression": "Das ist normal.", "sens": "c'est normal",
                     "note": "pour rassurer sans minimiser."},
                    {"expression": "zweihundert", "sens": "deux cents",
                     "note": "chiffre composé en un seul mot."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "toujours le son doux après i, e, ä, ö, ü.",
                     "exemples": ["ich", "auch", "mich"]},
                ],
            ),
            dialogue(
                titre="Ziele am Sprachkurs",
                presentation=(
                    "Le professeur demande à chaque élève son objectif ; Amina et "
                    "Jonas répondent."
                ),
                situation="Début du cours, exercise de production orale.",
                lignes=[
                    ("Herr Braun", "Erzählen Sie mir von Ihrem Ziel. Was möchten Sie erreichen?",
                     "Parlez-moi de votre objectif. Que voulez-vous atteindre ?"),
                    ("Amina", "Mein Ziel ist, in einem deutschen Krankenhaus zu arbeiten.",
                     "Mon objectif est de travailler dans un hôpital allemand."),
                    ("Herr Braun", "Und warum ist das Ihr Ziel?",
                     "Et pourquoi est-ce votre objectif ?"),
                    ("Amina", "Weil ich in Madagaskar Krankenpflegerin war und weil ich gern helfe.",
                     "Parce que j'étais infirmière à Madagascar et parce que j'aime aider."),
                    ("Herr Braun", "Gut. Und Sie, Jonas?",
                     "Bien. Et vous, Jonas ?"),
                    ("Jonas", "Mein Ziel ist es, meine Ausbildung abzuschließen.",
                     "Mon objectif est de terminer ma formation."),
                    ("Herr Braun", "Was sollten Sie tun, um Ihr Ziel zu erreichen?",
                     "Que devriez-vous faire pour atteindre votre objectif ?"),
                    ("Jonas", "Ich sollte jeden Tag üben und meine Fehler nicht fürchten.",
                     "Je devrais m'entraîner tous les jours et ne pas craindre mes erreurs."),
                    ("Herr Braun", "Das ist eine sehr gute Antwort. Viel Erfolg!",
                     "C'est une très bonne réponse. Bonne réussite !"),
                ],
                explications=[
                    {"expression": "Mein Ziel ist es, … zu …",
                     "sens": "mon objectif est de …",
                     "note": "on peut ajouter « es » avant la virgule ; les deux formes sont justes."},
                    {"expression": "meine Ausbildung abschließen",
                     "sens": "terminer ma formation",
                     "note": "abschließen = terminer (un examen, une formation)."},
                ],
                prononciation=[
                    {"son": "sp", "explication": "au début d'un mot, « sp » se prononce « shp ».",
                     "exemples": ["sprechen", "Spiel", "verstehen"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ü", "explication": "lèvres arrondies vers l'avant, comme « u » français.",
             "exemples": ["üben", "für", "Prüfung"]},
            {"son": "ß", "explication": "un long « s », jamais « b ».",
             "exemples": ["groß", "weiß", "heißen"]},
        ],
        erreurs=[
            ["Ich lerne meine Vokabeln jeden Tag.",
             "Ich lerne jeden Tag Vokabeln.",
             "on peut dire « meine Vokabeln », mais « Vokabeln » seul est plus naturel ici."],
            ["Du solltest alle Wörter auswendig lernen.",
             "Du solltest nicht alle Wörter auswendig lernen.",
             "conseil réaliste : inutile d'apprendre tout par cœur."],
        ],
        resume=(
            "Les possessifs mein / dein / sein / ihr / unser / euer suivent la "
            "déclinaison de l'article indéfini : mein / meinen / meinem. Pour "
            "conseiller : Du solltest …, Ich rate dir, … zu …. Pour formuler un "
            "objectif : Mein Ziel ist, … zu … ou Ich plane, … zu …, avec "
            "l'infinitif à la fin."
        ),
        essentiel=[
            "Possessifs : mein / meinen / meinem, deine / deinen / deinem.",
            "L'accord se fait avec l'objet possédé, pas avec le possesseur.",
            "Conseil : Du solltest … / Ich rate dir, … zu …",
            "Objectif : Mein Ziel ist, … zu … / Ich plane, … zu …",
        ],
        expressions=[
            "Kannst du mir einen Tipp geben ? — Peux-tu me donner un conseil ?",
            "Ich rate dir, … zu … — Je te conseille de …",
            "Mein Ziel ist, … zu … — Mon objectif est de …",
            "Was soll ich tun ? — Que dois-je faire ?",
            "Gern geschehen. — Avec plaisir / de rien.",
        ],
    ),
]

# ===========================================================================
# EXERCICES — espace EXERCICE (les seize formats)
# ===========================================================================
EXERCICES = [
    exercice("u01-l01-ex01", "u01", "u01-l01", "vocab-de-fr",
             "Reliez chaque mot allemand à sa traduction française.",
             [appariement("", [
                 ["der Vater", "le père"], ["die Mutter", "la mère"],
                 ["die Familie", "la famille"], ["das Kind", "l'enfant"],
                 ["die Verwandten", "les proches"], ["die Heimat", "le pays natal"],
                 ["der Sprachkurs", "le cours de langue"], ["die Ausbildung", "la formation"],
                 ["der Umzug", "le déménagement"], ["das Ziel", "l'objectif"],
             ], "Vérifiez l'article : der / die / das est indissociable du nom.")]),
    exercice("u01-l01-ex02", "u01", "u01-l01", "vocab-fr-de",
             "Reliez chaque mot français à sa traduction allemande.",
             [appariement("", [
                 ["le pays", "das Land"], ["la ville", "die Stadt"],
                 ["le document", "das Papier"], ["l'expérience", "die Erfahrung"],
                 ["le métier", "der Beruf"], ["le cours d'intégration", "der Integrationskurs"],
                 ["l'administration", "die Behörde"], ["la demande", "der Antrag"],
             ], "Pensez à l'article allemand complet : der / die / das.")]),
    exercice("u01-l01-ex03", "u01", "u01-l01", "articles-pluriels",
             "Choisissez la forme correcte.",
             [qcm("___ Vater kommt aus Algerien. (mein)",
                  ["Mein", "Meinen", "Meinem"], 0,
                  "nominatif masculin : mein, sans terminaison."),
              qcm("Ich lese ___ Buch jeden Tag. (mein)",
                  ["mein", "meine", "meinen"], 0,
                  "Buch est neutre : accusatif neutre = mein."),
              qcm("Ich helfe ___ Bruder. (mein)",
                  ["mein", "meinem", "meinen"], 1,
                  "helfen + datif : meinem."),
              qcm("___ Ziel ist eine Ausbildung. (unser)",
                  ["Unser", "Unsere", "Unseren"], 0,
                  "Ziel est neutre, nominatif : unser."),
              qcm("Ich habe ___ Prüfung gut vorbereitet. (mein)",
                  ["meine", "mein", "meinen"], 0,
                  "Prüfung est féminin, accusatif : meine.")]),
    exercice("u01-l01-ex04", "u01", "u01-l01", "conjugaison",
             "Mettez le verbe au Perfekt. Attention à l'auxiliaire.",
             [completion("Ich ___ drei Jahre in Berlin ___. (wohnen)",
                         ["habe … gewohnt", "habe gewohnt"], "wohnen → hat gewohnt."),
              completion("Ich ___ 2021 nach Deutschland ___. (kommen)",
                         ["bin … gekommen", "bin gekommen"], "kommen → sein."),
              completion("Ich ___ Deutsch ___. (lernen)",
                         ["habe … gelernt", "habe gelernt"], "lernen → hat gelernt."),
              completion("Ich ___ einen Sprachkurs ___. (besuchen)",
                         ["habe … besucht", "habe besucht"], "besuchen n'a pas de ge-."),
              completion("Ich ___ in einer Bäckerei ___. (arbeiten)",
                         ["habe … gearbeitet", "habe gearbeitet"], "arbeiten → hat gearbeitet.")]),
    exercice("u01-l02-ex01", "u01", "u01-l02", "grammaire",
             "Choisissez la bonne réponse.",
             [qcm("___ kommst du? — Aus Madagaskar.",
                  ["Woher", "Wo", "Wohin"], 0,
                  "l'origine : woher."),
              qcm("Ich wohne ___ vier Jahren in Berlin.",
                  ["seit", "für", "vor"], 0,
                  "seit + durée, avec le présent."),
              qcm("Bist du schon in München ___?",
                  ["gewesen", "gekommen", "gewohnt"], 0,
                  "sein + gewesen pour « être allé »."),
              qcm("Was hast du ___ gemacht? (vorher)",
                  ["vorher", "nachher", "später"], 0,
                  "vorher = avant."),
              qcm("Mein Ziel ist ___ eine Ausbildung zu machen.",
                  ["es,", ",", "zu"], 1,
                  "Mein Ziel ist, … zu … : la virgule suffit.")]),
    exercice("u01-l02-ex02", "u01", "u01-l02", "completion",
             "Complétez avec le mot qui convient.",
             [completion("Erzähl mir von deiner ___. (Heimat)",
                         ["Heimat"], "die Heimat = le pays natal."),
              completion("Ich wohne ___ drei Jahren hier. (seit)",
                         ["seit"], "seit + durée."),
              completion("Meine Familie wohnt in ___. (Leipzig)",
                         ["Leipzig"], "in + ville, sans article."),
              completion("Ich habe meinen Ausweis ___. (verlieren)",
                         ["verloren"], "verlieren → verloren.")]),
    exercice("u01-l02-ex03", "u01", "u01-l02", "ordre",
             "Remettez les mots dans l'ordre.",
             [ordre("ich / bin / 2021 / nach Berlin / gekommen",
                    ["Ich bin 2021 nach Berlin gekommen."],
                    "sujet + verbe + temps + lieu + participe."),
              ordre("habe / ich / drei Jahre / in Berlin / gewohnt",
                    ["Ich habe drei Jahre in Berlin gewohnt."],
                    "participe à la fin."),
              ordre("meine Familie / wohnt / noch / in Madagaskar",
                    ["Meine Familie wohnt noch in Madagaskar."],
                    "verbe en position 2."),
              ordre("ich / habe / Deutsch / gelernt / in Leipzig",
                    ["Ich habe in Leipzig Deutsch gelernt."],
                    "ordre libre des compléments, participe à la fin.")]),
    exercice("u01-l02-ex04", "u01", "u01-l02", "traduction-de-fr",
             "Traduisez en français.",
             [traduction("Ich bin aus Madagaskar nach Hamburg gekommen.",
                         ["Je suis venu de Madagascar à Hambourg.",
                          "Je suis venue de Madagascar à Hambourg."],
                         "sein + gekommen ; aus + pays."),
              traduction("Ich habe drei Jahre in einer WG gewohnt.",
                         ["J'ai vécu trois ans dans une colocation."],
                         "wohnen → gewohnt."),
              traduction("Mein Vater ist Bäcker von Beruf.",
                         ["Mon père est boulanger de profession."],
                         "von Beruf = de profession.")]),
    exercice("u01-l02-ex05", "u01", "u01-l02", "traduction-fr-de",
             "Traduisez en allemand.",
             [traduction("D'où viens-tu ?",
                         ["Woher kommst du?", "Woher kommst du"], "woher + verbe + sujet."),
              traduction("J'ai appris l'allemand à Berlin.",
                         ["Ich habe in Berlin Deutsch gelernt.",
                          "Ich habe in Berlin Deutsch gelernt"],
                         "haben + gelernt ; in + ville."),
              traduction("Mon objectif est une formation.",
                         ["Mein Ziel ist eine Ausbildung.",
                          "Mein Ziel ist eine Ausbildung"], "Ziel est neutre : mein."),
              traduction("Je me suis perdu le premier jour.",
                         ["Ich habe mich am ersten Tag verlaufen.",
                          "Ich habe mich am ersten Tag verlaufen"],
                         "sich verlaufen : réflexif au Perfekt.")]),
    exercice("u01-l02-ex06", "u01", "u01-l02", "comprehension-ecrite",
             "Lisez le texte et répondez aux questions.",
             [qcm("Texte : « Ich heiße Amina. Ich komme aus Madagaskar, aber ich wohne seit vier Jahren in Berlin. Ich habe einen Sprachkurs besucht und jetzt arbeite ich als Verkäuferin. Mein Ziel ist eine Ausbildung als Medizinische Fachangestellte. » — D'où vient Amina ?",
                  ["De Madagascar", "D'Allemagne", "De France"], 0,
                  "« Ich komme aus Madagaskar »."),
              qcm("Depuis combien de temps vit-elle à Berlin ?",
                  ["Quatre ans", "Deux ans", "Six ans"], 0,
                  "« seit vier Jahren »."),
              qcm("Que fait-elle maintenant ?",
                  ["Elle est vendeuse", "Elle est infirmière", "Elle est étudiante"], 0,
                  "« jetzt arbeite ich als Verkäuferin »."),
              qcm("Quel est son objectif ?",
                  ["Une formation d'assistante médico-technique",
                   "Un poste de cuisinière", "Des études de droit"], 0,
                  "« eine Ausbildung als Medizinische Fachangestellte ».")]),
    exercice("u01-l02-ex07", "u01", "u01-l02", "comprehension-orale",
             "Écoute indicative : recopiez la phrase entendue (prononciation).",
             [dictee("Écoute : « Woher kommst du ? »",
                     ["Woher kommst du?", "Woher kommst du"],
                     "woher = d'où ; la question monte à la fin."),
              dictee("Écoute : « Ich wohne seit vier Jahren hier. »",
                     ["Ich wohne seit vier Jahren hier.",
                      "Ich wohne seit vier Jahren hier"],
                     "seit + durée ; Jahren au datif."),
              dictee("Écoute : « Übung macht den Meister. »",
                     ["Übung macht den Meister.", "Übung macht den Meister"],
                     "proverbe : ü se prononce « u » arrondi.")]),
    exercice("u01-l03-ex01", "u01", "u01-l03", "dialogue-complet",
             "Complétez le dialogue avec les mots qui manquent.",
             [completion("Amina, ich bin Jonas. Und ___?",
                         ["du"], "présentation : und du ?"),
              completion("Ich ___ aus der Türkei.", ["komme"], "kommen aus."),
              completion("___ wohnst du?", ["Wo"], "lieu de vie : wo."),
              completion("Ich ___ seit vier Jahren in Berlin.", ["wohne"],
                         "wohnen, présent.")]),
    exercice("u01-l03-ex02", "u01", "u01-l03", "expression-ecrite",
             "Écrivez cinq phrases sur votre propre histoire (en allemand).",
             [production("Racontez : d'où vous venez, où vous vivez, ce que vous avez fait, votre objectif.",
                         "Ich komme aus … . Ich wohne seit … in … . Ich habe … gelernt / gearbeitet. Mein Ziel ist, … zu … .",
                         ["kommen aus", "wohnen in", "seit", "gelernt", "gearbeitet",
                          "Mein Ziel ist"],
                         "Utilisez le Perfekt pour les expériences, le présent pour la situation actuelle.",
                         "Écrivez d'abord en français, puis traduisez phrase par phrase.")]),
    exercice("u01-l03-ex03", "u01", "u01-l03", "expression-orale",
             "Préparez une présentation orale d'une minute (en allemand).",
             [production("Présentez-vous comme au dialogue : identité, origine, lieu de vie, expérience, objectif.",
                         "Ich heiße … . Ich komme aus … . Ich wohne seit … in … . Ich habe … . Mein Ziel ist, … zu … .",
                         ["ich heiße", "ich komme aus", "ich wohne", "ich habe",
                          "mein ziel ist"],
                         "Parlez lentement, regardez votre interlocuteur, souriez.",
                         "Enregistrez-vous si possible, puis réécoutez.")]),
    exercice("u01-l03-ex04", "u01", "u01-l03", "mise-en-situation",
             "Mise en situation : un collègue vous demande votre parcours.",
             [production("Votre collègue vous demande : « Woher kommst du ? Und was hast du gemacht ? » Répondez-lui en allemand.",
                         "Ich komme aus … . Ich habe … gearbeitet / gelernt. Jetzt wohne ich in … und … .",
                         ["ich komme aus", "ich habe", "gewohnt", "gearbeitet",
                          "gelernt", "jetzt"],
                         "Restez simple : sujet + verbe + complément, puis le Perfekt.",
                         "Jouez la scène avec un partenaire si possible.")]),
    exercice("u01-l03-ex05", "u01", "u01-l03", "mini-evaluation",
             "Mini-évaluation de l'unité 1 — vérifiez que vous maîtrisez les bases.",
             [qcm("Choisissez la phrase correcte.",
                  ["Ich bin nach Berlin gekommen.",
                   "Ich habe nach Berlin gekommen.",
                   "Ich bin nach Berlin kommen."], 0,
                  "kommen → sein, avec le participe."),
              completion("Ich habe meinen Ausweis ___. (verlieren)",
                         ["verloren"], "verloren, sans ge-."),
              qcm("« Woher kommen Sie ? » signifie :",
                  ["D'où venez-vous ?", "Où habitez-vous ?", "Que faites-vous ?"], 0,
                  "woher = d'où."),
              traduction("J'ai vécu trois ans dans une colocation.",
                         ["Ich habe drei Jahre in einer WG gewohnt.",
                          "Ich habe drei Jahre in einer WG gewohnt"],
                         "wohnen → gewohnt."),
              qcm("Choisissez le possessif correct : « Ich helfe ___ Bruder. »",
                  ["meinem", "mein", "meinen"], 0,
                  "helfen + datif : meinem.")]),
]

MODULE = [module(
    cle=CLE, numero=1, genre="unite",
    titre_de="Meine Geschichte", titre_fr="Mon histoire",
    resume_fr=(
        "Présenter une personne, raconter son parcours et ses expériences en "
        "Allemagne, parler de son apprentissage des langues et de ses objectifs. "
        "Grammaire : Perfekt (révision), participes sans ge-, possessifs."
    ),
    objectifs=[
        "Présenter une personne : identité, origine, famille, lieu de vie.",
        "Parler de ses expériences en Allemagne au Perfekt.",
        "Raconter sa propre histoire avec des phrases simples et cohérentes.",
        "Parler de son apprentissage des langues et donner des conseils.",
        "Expliquer ses objectifs linguistiques.",
    ],
    grammaire=("Perfekt (révision)\nPartizipien ohne ge-\nPossessivartikel"),
    lecons=LEÇONS, exercices=EXERCICES, couvre="1",
)]

# ===========================================================================
# ÉVALUATION DE FIN D'UNITÉ 1
# ===========================================================================
EVALUATION = {
    "cle": f"{CLE}-eval",
    "module_cle": CLE,
    "genre": "unite",
    "titre": "Évaluation unité 1 — Meine Geschichte",
    "consigne": (
        "Quatre compétences, quatre parties. HÖREN et LESEN sont corrigés "
        "automatiquement ; SCHREIBEN et SPRECHEN reçoivent une correction "
        "indicatif par mots-clés, à relire avec le modèle proposé."
    ),
    "parties": [
        {"competence": "HOREN", "titre": "HÖREN — écouter et comprendre",
         "questions": [
             dictee("Écoute : « Ich bin aus Madagaskar nach Berlin gekommen. »",
                    ["Ich bin aus Madagaskar nach Berlin gekommen.",
                     "Ich bin aus Madagaskar nach Berlin gekommen"],
                    "sein + gekommen ; aus + pays."),
             dictee("Écoute : « Ich wohne seit vier Jahren hier. »",
                    ["Ich wohne seit vier Jahren hier.",
                     "Ich wohne seit vier Jahren hier"],
                    "seit + durée."),
             qcm("Écoute : que demande la question « Woher kommst du ? »",
                 ["D'où viens-tu ?", "Où habites-tu ?", "Que fais-tu ?"], 0,
                 "woher = d'où."),
         ]},
        {"competence": "LESEN", "titre": "LESEN — lire et comprendre",
         "questions": [
             qcm("Texte : « Ich heiße Jonas. Ich komme aus der Türkei, aber ich wohne seit drei Jahren in Köln. Ich habe eine Ausbildung als Koch gemacht. Jetzt suche ich Arbeit. » — Quel est son métier ?",
                 ["Cuisinier", "Vendeur", "Infirmier"], 0,
                 "« eine Ausbildung als Koch »."),
             qcm("Où vit Jonas ?", ["À Cologne", "En Turquie", "À Berlin"], 0,
                 "« ich wohne seit drei Jahren in Köln »."),
             qcm("Quel temps sert à raconter ses expériences passées ?",
                 ["Le Perfekt", "Le futur", "Le passé simple"], 0,
                 "le Perfekt."),
         ]},
        {"competence": "SCHREIBEN", "titre": "SCHREIBEN — écrire",
         "questions": [
             production("Écrivez cinq phrases : présentez-vous et racontez une expérience en Allemagne.",
                       "Ich heiße … . Ich komme aus … . Ich wohne seit … in … . Ich habe … gelernt / gearbeitet. Mein Ziel ist, … zu … .",
                       ["ich heiße", "ich komme aus", "ich wohne", "ich habe",
                        "gelernt", "gearbeitet", "mein ziel ist"],
                       "Utilisez le Perfekt pour le passé et le présent pour le présent.",
                       "Relisez-vous : auxiliaire haben ou sein ?"),
         ]},
        {"competence": "SPRECHEN", "titre": "SPRECHEN — parler",
         "questions": [
             production("Présentez-vous oralement en une minute (identité, origine, lieu de vie, expérience, objectif).",
                       "Ich heiße … . Ich komme aus … . Ich wohne in … . Ich habe … . Mein Ziel ist, … zu … .",
                       ["ich heiße", "ich komme aus", "ich wohne", "ich habe",
                        "mein ziel ist"],
                       "Parlez lentement et regardez votre interlocuteur.",
                       "Enregistrez-vous si possible."),
         ]},
    ],
}
