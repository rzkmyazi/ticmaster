# -*- coding: utf-8 -*-
"""Unité 9 — GESUND LEBEN (Vivre en bonne santé).

Thème du manuel : santé et mode de vie.
Objectifs : comprendre les informations de santé · prendre rendez-vous chez le
médecin · comprendre une ordonnance · parler de ses habitudes de vie · dire ce
qu'il faut faire · donner un conseil · comprendre une recommandation · décrire
des symptômes.

Grammaire du sommaire : sollte + Infinitiv (conseils).

**Contenu original.**
"""
from __future__ import annotations

from ._util import (appariement, completion, dialogue, dictee, exercice, grammaire,
                    lecon, module, mot, ordre, production, qcm, traduction)

CLE = "u09"

LEÇONS = [
    lecon(
        cle=f"{CLE}-l01", ordre=1, minutes=30,
        titre_de="Beim Arzt",
        titre_fr="Chez le médecin",
        objectifs=[
            "Prendre rendez-vous chez le médecin.",
            "Décrire des symptômes.",
            "Comprendre une ordonnance.",
        ],
        intro=(
            "En Allemagne, on va d'abord chez le **Hausarzt** (médecin généraliste). "
            "On prend rendez-vous par téléphone et on décrit ses symptômes : "
            "**Ich habe Fieber**, **Ich habe Halsschmerzen**. Le médecin rédige "
            "une **Rezept** (ordonnance) pour la pharmacie (**die Apotheke**)."
        ),
        grammaire=[
            grammaire(
                titre="1. sollte + Infinitiv : donner un conseil",
                texte=(
                    "**sollte** est le prétérit de **sollen** et sert à donner un "
                    "conseil atténué : **Sie sollten mehr Wasser trinken.** "
                    "(Vous devriez boire plus d'eau). On conjugue **sollte**, puis "
                    "l'infinitif à la fin.\n\n"
                    "Formes : **ich sollte**, **du solltest**, **er/sie/es "
                    "sollte**, **wir sollten**, **ihr solltet**, **sie/Sie "
                    "sollten**."
                ),
                tableau={
                    "entetes": ["Sujet", "Forme", "Exemple"],
                    "lignes": [
                        ["ich", "sollte", "Ich sollte mehr schlafen."],
                        ["du", "solltest", "Du solltest zum Arzt gehen."],
                        ["er/sie/es", "sollte", "Er sollte ruhig sein."],
                        ["wir", "sollten", "Wir sollten Sport machen."],
                        ["ihr", "solltet", "Ihr solltet vorsichtig sein."],
                        ["Sie", "sollten", "Sie sollten viel trinken."],
                    ],
                },
                exemples=[
                    ["Sie sollten mehr Wasser trinken.", "Vous devriez boire plus d'eau.",
                     "conseil"],
                    ["Du solltest dich ausruhen.", "Tu devrais te reposer.", "conseil"],
                    ["Wir sollten öfter Sport machen.",
                     "Nous devrions faire du sport plus souvent.", "conseil"],
                    ["Er sollte nicht rauchen.", "Il ne devrait pas fumer.", "conseil"],
                    ["Ihr solltet vorsichtig sein.", "Vous devriez être prudents.", "conseil"],
                ],
                erreurs=[
                    ["Du solltest du mehr schlafen.",
                     "Du solltest mehr schlafen.", "pas de répétition du pronom."],
                    ["Du solltest Wasser trinken.", "Du solltest Wasser trinken.",
                     "correct : infinitif à la fin."],
                ],
                comparaison=(
                    "En français, « tu devrais » exprime un conseil. L'allemand "
                    "utilise sollte + infinitif, avec l'infinitif à la fin."
                ),
                conseil="sollte = conseil atténué ; infinitif à la fin.",
            ),
            grammaire(
                titre="2. Décrire des symptômes",
                texte=(
                    "Symptômes : **Fieber** (fièvre), **Halsschmerzen** (maux de "
                    "gorge), **Husten** (toux), **Kopfschmerzen** (maux de tête), "
                    "**Schnupfen** (rhume), **Bauchschmerzen** (maux de ventre). "
                    "Verbes : **Ich habe Fieber**, **Ich huste**, **Mir ist "
                    "schwindelig**, **Ich fühle mich schwach**."
                ),
                tableau={
                    "entetes": ["Symptôme", "Allemand"],
                    "lignes": [
                        ["fièvre", "das Fieber"],
                        ["maux de gorge", "die Halsschmerzen"],
                        ["toux", "der Husten"],
                        ["maux de tête", "die Kopfschmerzen"],
                        ["rhume", "der Schnupfen"],
                        ["maux de ventre", "die Bauchschmerzen"],
                    ],
                },
                exemples=[
                    ["Ich habe Fieber.", "J'ai de la fièvre.", "Fieber"],
                    ["Ich habe Halsschmerzen.", "J'ai mal à la gorge.", "Halsschmerzen"],
                    ["Ich huste seit drei Tagen.", "Je tousse depuis trois jours.",
                     "husten"],
                    ["Mir ist schwindelig.", "J'ai des vertiges.", "schwindelig"],
                    ["Ich fühle mich schwach.", "Je me sens faible.", "schwach"],
                ],
                erreurs=[
                    ["Ich habe Hals.", "Ich habe Halsschmerzen.", "Halsschmerzen."],
                ],
                conseil="Schmerzen est toujours au pluriel : Halsschmerzen, Kopfschmerzen.",
            ),
        ],
        vocabulaire=[
            mot("der Arzt (die Ärzte)", "le médecin", "Der Arzt ist da.",
                "Le médecin est là."),
            mot("die Ärztin (die Ärztinnen)", "la médecin", "Die Ärztin hilft.",
                "La médecin aide."),
            mot("das Fieber (sans pluriel)", "la fièvre", "Ich habe Fieber.",
                "J'ai de la fièvre."),
            mot("die Halsschmerzen (pluriel)", "les maux de gorge",
                "Ich habe Halsschmerzen.", "J'ai mal à la gorge."),
            mot("der Husten (sans pluriel)", "la toux", "Ich huste.",
                "Je tousse."),
            mot("die Kopfschmerzen (pluriel)", "les maux de tête",
                "Ich habe Kopfschmerzen.", "J'ai mal à la tête."),
            mot("der Schnupfen (die Schnupfen)", "le rhume", "Ich habe Schnupfen.",
                "J'ai le rhume."),
            mot("die Apotheke (die Apotheken)", "la pharmacie",
                "Die Apotheke ist offen.", "La pharmacie est ouverte."),
            mot("das Rezept (die Rezepte)", "l'ordonnance", "Das Rezept ist da.",
                "L'ordonnance est là."),
            mot("die Tablette (die Tabletten)", "le comprimé",
                "Die Tablette ist klein.", "Le comprimé est petit."),
            mot("der Termin (die Termine)", "le rendez-vous",
                "Der Termin ist um zehn.", "Le rendez-vous est à dix heures."),
            mot("schwindelig", "avoir des vertiges", "Mir ist schwindelig.",
                "J'ai des vertiges."),
            mot("husten", "tousser", "Ich huste.", "Je tousse."),
            mot("schwitzen", "transpirer", "Ich schwitze.", "Je transpire."),
            mot("sich ausruhen", "se reposer", "Ich ruhe mich aus.", "Je me repose."),
        ],
        dialogues=[
            dialogue(
                titre="Einen Arzttermin vereinbaren",
                presentation="Amina prend rendez-vous chez le médecin.",
                situation="Au téléphone, un lundi matin.",
                lignes=[
                    ("Amina", "Guten Tag, ich möchte gern einen Termin bei der Ärztin machen.",
                     "Bonjour, je voudrais prendre rendez-vous chez la médecin."),
                    ("Sekretärin", "Natürlich. Wann passt es Ihnen?",
                     "Bien sûr. Quand vous convient-il ?"),
                    ("Amina", "Morgen um zehn Uhr, wenn möglich.",
                     "Demain à dix heures, si possible."),
                    ("Sekretärin", "Um zehn Uhr ist leider nichts frei. Um 11 Uhr?",
                     "À dix heures, malheureusement il n'y a rien de libre. À 11 heures ?"),
                    ("Amina", "Das passt. Vielen Dank!", "Ça convient. Merci !"),
                    ("Sekretärin", "Bitte. Was fehlt Ihnen?",
                     "Je vous en prie. Qu'est-ce qui ne va pas ?"),
                ],
                explications=[
                    {"expression": "Was fehlt Ihnen?", "sens": "qu'est-ce qui ne va pas ?",
                     "note": "fehlen + datif."},
                    {"expression": "Um zehn Uhr ist nichts frei.",
                     "sens": "à dix heures il n'y a rien de libre",
                     "note": "frei = libre."},
                ],
                prononciation=[
                    {"son": "st", "explication": "« sht ».", "exemples": ["ist", "Stein", "bestehen"]},
                ],
            ),
            dialogue(
                titre="Die Symptome schildern",
                presentation="Amina décrit ses symptômes à la médecin.",
                situation="Au cabinet, le mardi.",
                lignes=[
                    ("Ärztin", "Guten Tag, Frau Rasoanaivo. Was fehlt Ihnen?",
                     "Bonjour, Mme Rasoanaivo. Qu'est-ce qui ne va pas ?"),
                    ("Amina", "Ich habe Halsschmerzen und Husten.",
                     "J'ai mal à la gorge et je tousse."),
                    ("Ärztin", "Seit wann?", "Depuis quand ?"),
                    ("Amina", "Seit drei Tagen. Und ich habe leichtes Fieber.",
                     "Depuis trois jours. Et j'ai un peu de fièvre."),
                    ("Ärztin", "Sie sollten sich ausruhen und viel trinken.",
                     "Vous devriez vous reposer et beaucoup boire."),
                    ("Amina", "Danke. Brauche ich ein Rezept?", "Merci. Il me faut une ordonnance ?"),
                ],
                explications=[
                    {"expression": "Seit wann?", "sens": "depuis quand ?",
                     "note": "seit + point de départ."},
                    {"expression": "Sie sollten …", "sens": "vous devriez…",
                     "note": "conseil atténué."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux.", "exemples": ["ich", "auch", "durch"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "pf", "explication": "« pf ».", "exemples": ["Pfeffer", "Apfel", "Kopf"]},
        ],
        erreurs=[
            ["Ich habe Hals.", "Ich habe Halsschmerzen.", "Halsschmerzen."],
            ["Du solltest du mehr schlafen.", "Du solltest mehr schlafen.",
             "pas de répétition."],
        ],
        resume=(
            "Chez le médecin : Termin, Symptome, Rezept. Conseils : sollte + "
            "infinitif à la fin. Symptômes : Fieber, Halsschmerzen, Husten, "
            "Kopfschmerzen, Schnupfen."
        ),
        essentiel=[
            "Prendre rendez-vous : Ich möchte einen Termin machen.",
            "Décrire : Ich habe Fieber / Halsschmerzen.",
            "Conseiller : Sie sollten + infinitif.",
            "À la pharmacie : das Rezept, die Tablette.",
        ],
        expressions=[
            "Was fehlt Ihnen ? — Qu'est-ce qui ne va pas ?",
            "Ich habe Fieber. — J'ai de la fièvre.",
            "Ich habe Halsschmerzen. — J'ai mal à la gorge.",
            "Sie sollten sich ausruhen. — Vous devriez vous reposer.",
        ],
    ),
    lecon(
        cle=f"{CLE}-l02", ordre=2, minutes=30,
        titre_de="Gesundheit und Rezepte",
        titre_fr="Santé et ordonnances",
        objectifs=[
            "Comprendre une ordonnance.",
            "Parler de ses habitudes.",
            "Donner un conseil de santé.",
        ],
        intro=(
            "À la pharmacie, on présente la **Rezept** et on reçoit les "
            "**Tabletten** avec une notice (**Gebrauchsinformation**). Comprendre "
            "les informations importantes : **dreimal täglich** (trois fois par "
            "jour), **nach dem Essen** (après le repas), **dosierung** (dosage)."
        ),
        grammaire=[
            grammaire(
                titre="1. Comprendre les informations de santé",
                texte=(
                    "Les informations de santé utilisent des constructions "
                    "courtes : **dreimal täglich** (trois fois par jour), **vor "
                    "dem Essen** (avant le repas), **nach dem Essen** (après le "
                    "repas), **bei Schmerzen** (en cas de douleur), **nicht mehr "
                    "als drei Tabletten** (pas plus de trois comprimés). L'impératif "
                    "ou l'infinitif est rare : on écrit surtout des listes."
                ),
                tableau={
                    "entetes": ["Information", "Exemple"],
                    "lignes": [
                        ["fréquence", "dreimal täglich"],
                        ["moment", "vor dem Essen / nach dem Essen"],
                        ["condition", "bei Schmerzen"],
                        ["quantité", "nicht mehr als drei Tabletten"],
                        ["durée", "für eine Woche"],
                    ],
                },
                exemples=[
                    ["Nehmen Sie das Medikament dreimal täglich.",
                     "Prenez le médicament trois fois par jour.", "fréquence"],
                    ["Einnehmen nach dem Essen.", "À prendre après le repas.", "moment"],
                    ["Nur bei Schmerzen!", "Uniquement en cas de douleur !", "condition"],
                    ["Nicht mehr als drei Tabletten pro Tag.",
                     "Pas plus de trois comprimés par jour.", "quantité"],
                    ["Das Medikament ist für eine Woche.",
                     "Le médicament est pour une semaine.", "durée"],
                ],
                erreurs=[
                    ["Nehmen Sie das Medikament dreimal täglich.",
                     "Nehmen Sie das Medikament dreimal täglich.", "correct."],
                ],
                conseil="Repérez : fréquence (dreimal täglich), moment (vor/nach dem Essen).",
            ),
            grammaire(
                titre="2. Parler de ses habitudes",
                texte=(
                    "Habitudes : **Ich trinke morgens Kaffee**, **Ich gehe oft "
                    "zum Arzt**, **Ich mache gern Sport**, **Ich esse gesund**, "
                    "**Ich schlafe viel**. Pour comparer : **mehr**, **weniger**, "
                    "**öfter**, **seltener**."
                ),
                tableau={
                    "entetes": ["Habitude", "Allemand"],
                    "lignes": [
                        ["boire", "Ich trinke viel Wasser."],
                        ["manger", "Ich esse gesund."],
                        ["dormir", "Ich schlafe sieben Stunden."],
                        ["faire du sport", "Ich mache oft Sport."],
                        ["aller chez le médecin", "Ich gehe zum Arzt."],
                    ],
                },
                exemples=[
                    ["Ich trinke viel Wasser.", "Je bois beaucoup d'eau.", "habitude"],
                    ["Ich esse gesund.", "Je mange sainement.", "habitude"],
                    ["Ich schlafe sieben Stunden.", "Je dors sept heures.", "habitude"],
                    ["Ich mache oft Sport.", "Je fais souvent du sport.", "habitude"],
                    ["Ich gehe selten zum Arzt.", "Je vais rarement chez le médecin.",
                     "souvent"],
                ],
                erreurs=[
                    ["Ich trinke viel Wasser.", "Ich trinke viel Wasser.", "correct."],
                ],
                conseil="Mehr/weniger/öfter/seltener pour comparer les habitudes.",
            ),
        ],
        vocabulaire=[
            mot("die Apotheke (die Apotheken)", "la pharmacie",
                "Die Apotheke ist offen.", "La pharmacie est ouverte."),
            mot("das Rezept (die Rezepte)", "l'ordonnance", "Das Rezept ist da.",
                "L'ordonnance est là."),
            mot("die Tablette (die Tabletten)", "le comprimé",
                "Die Tablette ist klein.", "Le comprimé est petit."),
            mot("die Gebrauchsinformation (die Gebrauchsinformationen)", "la notice",
                "Die Information ist lang.", "La notice est longue."),
            mot("die Dosierung (die Dosierungen)", "le dosage", "Die Dosierung ist wichtig.",
                "Le dosage est important."),
            mot("das Medikament (die Medikamente)", "le médicament",
                "Das Medikament ist da.", "Le médicament est là."),
            mot("die Salbe (die Salben)", "la pommade", "Die Salbe ist weiß.",
                "La pommade est blanche."),
            mot("das Pflaster (die Pflaster)", "le pansement", "Das Pflaster ist klein.",
                "Le pansement est petit."),
            mot("die Spritze (die Spritzen)", "la piqûre", "Die Spritze ist klein.",
                "La piqûre est petite."),
            mot("die Krankheit (die Krankheiten)", "la maladie",
                "Die Krankheit ist nicht schwer.", "La maladie n'est pas grave."),
            mot("gesund", "en bonne santé", "Ich bin gesund.", "Je suis en bonne santé."),
            mot("krank", "malade", "Ich bin krank.", "Je suis malade."),
            mot("schwer", "grave", "Die Krankheit ist schwer.", "La maladie est grave."),
            mot("einnehmen", "prendre (un médicament)", "Ich nehme die Tablette ein.",
                "Je prends le comprimé."),
            mot("trinken", "boire", "Ich trinke Wasser.", "Je bois de l'eau."),
        ],
        dialogues=[
            dialogue(
                titre="In der Apotheke",
                presentation="Amina achète un médicament à la pharmacie.",
                situation="À la pharmacie, un mercredi.",
                lignes=[
                    ("Amina", "Guten Tag, ich habe ein Rezept.", "Bonjour, j'ai une ordonnance."),
                    ("Apothekerin", "Guten Tag. Einen Moment bitte.", "Bonjour. Un instant, s'il vous plaît."),
                    ("Amina", "Danke.", "Merci."),
                    ("Apothekerin", "Hier bitte. Dreimal täglich eine Tablette, nach dem Essen.",
                     "Voilà. Trois fois par jour un comprimé, après le repas."),
                    ("Amina", "Bekomme ich die Tabletten ohne Rezept?", "Puis-je avoir les comprimés sans ordonnance ?"),
                    ("Apothekerin", "Nein, nur mit Rezept.", "Non, uniquement avec ordonnance."),
                ],
                explications=[
                    {"expression": "Dreimal täglich", "sens": "trois fois par jour",
                     "note": "fréquence."},
                    {"expression": "nur mit Rezept", "sens": "uniquement avec ordonnance",
                     "note": "mit + datif."},
                ],
                prononciation=[
                    {"son": "pf", "explication": "« pf ».", "exemples": ["Apfel", "Pfeffer", "Kopf"]},
                ],
            ),
            dialogue(
                titre="Gewohnheiten beschreiben",
                presentation="Jonas parle de ses habitudes à Amina.",
                situation="Dans un parc, un dimanche.",
                lignes=[
                    ("Amina", "Was machst du, um gesund zu bleiben?",
                     "Que fais-tu pour rester en bonne santé ?"),
                    ("Jonas", "Ich trinke viel Wasser und ich mache oft Sport.",
                     "Je bois beaucoup d'eau et je fais souvent du sport."),
                    ("Amina", "Wie oft machst du Sport?", "Combien de fois fais-tu du sport ?"),
                    ("Jonas", "Dreimal pro Woche. Und ich schlafe sieben Stunden.",
                     "Trois fois par semaine. Et je dors sept heures."),
                    ("Amina", "Du solltest auch mehr Obst essen.", "Tu devrais aussi manger plus de fruits."),
                    ("Jonas", "Das stimmt. Ich esse selten Obst.", "C'est vrai. Je mange rarement des fruits."),
                ],
                explications=[
                    {"expression": "Was machst du, um gesund zu bleiben?",
                     "sens": "que fais-tu pour rester en bonne santé ?",
                     "note": "um … zu + infinitif (but)."},
                    {"expression": "dreimal pro Woche",
                     "sens": "trois fois par semaine", "note": "fréquence."},
                ],
                prononciation=[
                    {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "mein", "Zeit"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "au", "explication": "« aou ».", "exemples": ["auch", "Haus", "drauf"]},
        ],
        erreurs=[
            ["Nehmen Sie das Medikament dreimal täglich.", "Nehmen Sie das Medikament dreimal täglich.",
             "correct."],
            ["Ich trinke viel Wasser.", "Ich trinke viel Wasser.", "correct."],
        ],
        resume=(
            "À la pharmacie : Rezept, Tablette, Gebrauchsinformation. "
            "Informations : dreimal täglich, nach dem Essen, bei Schmerzen. "
            "Habitudes : trinken, essen, schlafen, Sport machen."
        ),
        essentiel=[
            "Comprendre : dreimal täglich, nach dem Essen.",
            "Habitudes : ich trinke viel Wasser.",
            "Conseil : Sie sollten …",
            "Vocabulaire : Apotheke, Rezept, Tablette, Medikament.",
        ],
        expressions=[
            "Ich habe ein Rezept. — J'ai une ordonnance.",
            "Dreimal täglich. — Trois fois par jour.",
            "Nach dem Essen. — Après le repas.",
            "Nur mit Rezept. — Uniquement sur ordonnance.",
        ],
    ),
    lecon(
        cle=f"{CLE}-l03", ordre=3, minutes=30,
        titre_de="Gesund leben — Beratung und Vorsorge",
        titre_fr="Vivre en bonne santé — conseil et prévention",
        objectifs=[
            "Comprendre une recommandation de prévention.",
            "Parler des comportements sains.",
            "Donner des conseils de santé variés.",
        ],
        intro=(
            "En Allemagne, la prévention est importante : **Vorsorgeuntersuchung** "
            "(examen préventif), **Impfung** (vaccination), **Vorsorge** "
            "(prévention). On donne des conseils : **Sie sollten sich impfen "
            "lassen**, **Rauchen ist ungesund**."
        ),
        grammaire=[
            grammaire(
                titre="1. Conseils et recommandations",
                texte=(
                    "Outre **sollte**, on emploie des tournures plus générales : "
                    "**Es ist wichtig, … zu …**, **Man sollte …**, **Es lohnt "
                    "sich, … zu …**, **Rauchen ist ungesund.** Pour les "
                    "recommandations officielles : **Es wird empfohlen, … zu …** "
                    "(passif)."
                ),
                tableau={
                    "entetes": ["Intention", "Formule"],
                    "lignes": [
                        ["conseil", "Sie sollten sich impfen lassen."],
                        ["importance", "Es ist wichtig, gesund zu essen."],
                        ["on", "Man sollte viel trinken."],
                        ["intéressant", "Es lohnt sich, Sport zu machen."],
                        ["recommandation officielle", "Es wird empfohlen, … zu …"],
                    ],
                },
                exemples=[
                    ["Sie sollten sich impfen lassen.", "Vous devriez vous faire vacciner.",
                     "conseil"],
                    ["Es ist wichtig, gesund zu essen.",
                     "Il est important de manger sainement.", "importance"],
                    ["Man sollte viel trinken.", "On devrait beaucoup boire.", "man"],
                    ["Es lohnt sich, Sport zu machen.",
                     "Ça vaut la peine de faire du sport.", "es lohnt sich"],
                    ["Es wird empfohlen, sich regelmäßig zu bewegen.",
                     "Il est recommandé de bouger régulièrement.", "passif"],
                ],
                erreurs=[
                    ["Es ist wichtig, gesund zu essen.", "Es ist wichtig, gesund zu essen.",
                     "correct."],
                ],
                conseil="sollte = conseil personnel ; es wird empfohlen = recommandation officielle.",
            ),
            grammaire(
                titre="2. Comprendre les informations sur la santé",
                texte=(
                    "Les termes de la prévention : **die Vorsorgeuntersuchung** "
                    "(examen préventif), **die Impfung** (vaccination), **die "
                    "Krebsvorsorge** (dépistage du cancer), **der Blutdruck** "
                    "(tension), **der Check-up** (bilan). Verbes : **sich "
                    "untersuchen lassen** (se faire examiner), **sich impfen "
                    "lassen** (se faire vacciner), **messen** (mesurer)."
                ),
                tableau={
                    "entetes": ["Terme", "Allemand"],
                    "lignes": [
                        ["examen préventif", "die Vorsorgeuntersuchung"],
                        ["vaccination", "die Impfung"],
                        ["dépistage", "die Krebsvorsorge"],
                        ["tension", "der Blutdruck"],
                        ["bilan", "der Check-up"],
                    ],
                },
                exemples=[
                    ["Ich lasse mich einmal im Jahr untersuchen.",
                     "Je me fais examiner une fois par an.", "sich untersuchen lassen"],
                    ["Die Impfung ist kostenlos.", "La vaccination est gratuite.", "Impfung"],
                    ["Der Arzt misst den Blutdruck.", "Le médecin mesure la tension.",
                     "Blutdruck messen"],
                    ["Ich mache einen Check-up.", "Je fais un bilan.", "Check-up"],
                    ["Die Krebsvorsorge ist wichtig.", "Le dépistage du cancer est important.",
                     "Krebsvorsorge"],
                ],
                erreurs=[
                    ["Ich lasse mich untersuchen.", "Ich lasse mich untersuchen.", "correct."],
                ],
                conseil="sich + infinitif + lassen = se faire …",
            ),
        ],
        vocabulaire=[
            mot("die Vorsorgeuntersuchung (die Vorsorgeuntersuchungen)", "l'examen préventif",
                "Die Untersuchung ist jährlich.", "L'examen est annuel."),
            mot("die Impfung (die Impfungen)", "la vaccination", "Die Impfung ist gratis.",
                "La vaccination est gratuite."),
            mot("der Blutdruck (die Blutdrucke)", "la tension",
                "Der Blutdruck ist hoch.", "La tension est haute."),
            mot("der Check-up (die Check-ups)", "le bilan", "Der Check-up ist wichtig.",
                "Le bilan est important."),
            mot("die Krebsvorsorge (sans pluriel)", "le dépistage du cancer",
                "Die Krebsvorsorge ist wichtig.", "Le dépistage du cancer est important."),
            mot("die Ernährung (die Ernährungen)", "l'alimentation",
                "Die Ernährung ist gesund.", "L'alimentation est saine."),
            mot("die Bewegung (die Bewegungen)", "le mouvement, l'exercice",
                "Bewegung ist gut.", "L'exercice est bon."),
            mot("der Stress (sans pluriel)", "le stress", "Ich habe Stress.",
                "J'ai du stress."),
            mot("die Entspannung (die Entspannungen)", "la détente",
                "Entspannung ist wichtig.", "La détente est importante."),
            mot("das Obst (sans pluriel)", "les fruits", "Ich esse Obst.",
                "Je mange des fruits."),
            mot("das Gemüse (sans pluriel)", "les légumes", "Ich esse Gemüse.",
                "Je mange des légumes."),
            mot("rauchen", "fumer", "Ich rauche nicht.", "Je ne fume pas."),
            mot("untersuchen", "examiner", "Der Arzt untersucht mich.",
                "Le médecin m'examine."),
            mot("messen", "mesurer", "Der Arzt misst den Blutdruck.",
                "Le médecin mesure la tension."),
            mot("bewegen", "bouger", "Ich bewege mich oft.", "Je bouge souvent."),
        ],
        dialogues=[
            dialogue(
                titre="Eine Vorsorgeuntersuchung",
                presentation="Jonas parle de son examen préventif au médecin.",
                situation="Au cabinet, un jeudi.",
                lignes=[
                    ("Jonas", "Ich möchte eine Vorsorgeuntersuchung machen.",
                     "Je voudrais faire un examen préventif."),
                    ("Arzt", "Gut. Wir untersuchen Sie einmal im Jahr.",
                     "Bien. Nous vous examinons une fois par an."),
                    ("Jonas", "Was untersuchen Sie?", "Qu'examinez-vous ?"),
                    ("Arzt", "Wir messen den Blutdruck und untersuchen den Magen.",
                     "Nous mesurons la tension et examinons l'estomac."),
                    ("Jonas", "Das ist gut. Ich lasse mich auch gern impfen.",
                     "C'est bien. Je me fais aussi volontiers vacciner."),
                    ("Arzt", "Sehr gut. Das ist wichtig.", "Très bien. C'est important."),
                ],
                explications=[
                    {"expression": "Ich lasse mich gern impfen.",
                     "sens": "je me fais volontiers vacciner",
                     "note": "sich + infinitif + lassen."},
                    {"expression": "einmal im Jahr",
                     "sens": "une fois par an", "note": "fréquence."},
                ],
                prononciation=[
                    {"son": "ü", "explication": "« u » arrondi.", "exemples": ["für", "über", "müssen"]},
                ],
            ),
            dialogue(
                titre="Gesunde Tipps geben",
                presentation="Leila donne des conseils pour rester en forme.",
                situation="Dans la cuisine, un samedi.",
                lignes=[
                    ("Leila", "Was soll ich essen, um gesund zu bleiben?",
                     "Que dois-je manger pour rester en bonne santé ?"),
                    ("Amina", "Sie sollten viel Obst und Gemüse essen.",
                     "Vous devriez manger beaucoup de fruits et légumes."),
                    ("Leila", "Und was ist mit Stress?", "Et qu'en est-il du stress ?"),
                    ("Amina", "Entspannung ist wichtig. Machen Sie Sport!",
                     "La détente est importante. Faites du sport !"),
                    ("Leila", "Das ist ein guter Rat.", "C'est un bon conseil."),
                    ("Amina", "Rauchen ist ungesund.", "Fumer est malsain."),
                ],
                explications=[
                    {"expression": "Was ist mit Stress?",
                     "sens": "qu'en est-il du stress ?",
                     "note": "was ist mit + datif."},
                    {"expression": "Das ist ein guter Rat.",
                     "sens": "c'est un bon conseil", "note": "der Rat."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux.", "exemples": ["ich", "auch", "durch"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ö", "explication": "eu fermé.", "exemples": ["schön", "können", "hören"]},
        ],
        erreurs=[
            ["Du solltest du mehr schlafen.", "Du solltest mehr schlafen.",
             "pas de répétition."],
            ["Ich lasse mich untersuchen.", "Ich lasse mich untersuchen.", "correct."],
        ],
        resume=(
            "Conseils : sollte, es ist wichtig…, man sollte, es wird empfohlen. "
            "Prévention : Vorsorgeuntersuchung, Impfung, Blutdruck, Check-up. "
            "Habitudes : Obst, Gemüse, Bewegung, Entspannung."
        ),
        essentiel=[
            "sollte + infinitif ; es wird empfohlen + zu.",
            "sich untersuchen / impfen lassen.",
            "Vocabulaire : die Impfung, der Blutdruck, der Check-up.",
            "Vie saine : Obst, Gemüse, Bewegung, Entspannung.",
        ],
        expressions=[
            "Sie sollten sich impfen lassen. — Vous devriez vous faire vacciner.",
            "Es wird empfohlen, … zu … — Il est recommandé de …",
            "Rauchen ist ungesund. — Fumer est malsain.",
            "Entspannung ist wichtig. — La détente est importante.",
        ],
    ),
]

EXERCICES = [
    exercice("u09-l01-ex01", "u09", "u09-l01", "vocab-de-fr",
             "Reliez chaque mot allemand à sa traduction française.",
             [appariement("", [
                 ["der Arzt", "le médecin"], ["das Fieber", "la fièvre"],
                 ["die Halsschmerzen", "les maux de gorge"], ["der Husten", "la toux"],
                 ["die Kopfschmerzen", "les maux de tête"], ["der Schnupfen", "le rhume"],
                 ["die Apotheke", "la pharmacie"], ["das Rezept", "l'ordonnance"],
                 ["die Tablette", "le comprimé"], ["der Termin", "le rendez-vous"],
             ], "Vérifiez l'article.")]),
    exercice("u09-l01-ex02", "u09", "u09-l01", "vocab-fr-de",
             "Reliez chaque mot français à sa traduction allemande.",
             [appariement("", [
                 ["tousser", "husten"], ["se reposer", "sich ausruhen"],
                 ["la notice", "die Gebrauchsinformation"], ["le médicament", "das Medikament"],
                 ["la pommade", "die Salbe"], ["le pansement", "das Pflaster"],
                 ["la vaccination", "die Impfung"], ["la tension", "der Blutdruck"],
                 ["le bilan", "der Check-up"], ["les fruits", "das Obst"],
             ], "Pensez à l'article.")]),
    exercice("u09-l01-ex03", "u09", "u09-l01", "articles-pluriels",
             "Choisissez la forme correcte.",
             [qcm("Ich habe ___ Halsschmerzen. (die)",
                  ["Halsschmerzen", "Halsschmerze", "Halsschmerz"], 0, "pluriel."),
              qcm("Ich habe ___ . (Fieber)",
                  ["Fieber", "Febers", "Fiebern"], 0, "invariable."),
              qcm("Die ___ ist klein. (Tablette)",
                  ["Tablette", "Tabletten", "Tablettes"], 0, "singulier."),
              qcm("Das ___ ist da. (Rezept)",
                  ["Rezept", "Rezepte", "Rezepts"], 0, "singulier."),
              qcm("Ich habe ___ . (Kopfschmerzen)",
                  ["Kopfschmerzen", "Kopfschmerze", "Kopfschmerz"], 0, "pluriel.")]),
    exercice("u09-l01-ex04", "u09", "u09-l01", "conjugaison",
             "Conjuguez les verbes au présent.",
             [completion("Ich ___ Fieber. (haben)",
                         ["habe"], "1re personne."),
              completion("Ich ___ . (husten)",
                         ["huste"], "1re personne."),
              completion("Ich ___ mich ___. (ausruhen)",
                         ["ruhe", "aus"], "séparable."),
              completion("Ich ___ das Medikament ___. (einnehmen)",
                         ["nehme", "ein"], "séparable.")]),
    exercice("u09-l02-ex01", "u09", "u09-l02", "grammaire",
             "Choisissez la forme correcte de sollte.",
             [qcm("Du ___ mehr Wasser trinken. (solltest)",
                  ["solltest", "sollte", "solltest"], 0, "du : solltest."),
              qcm("Er ___ sich ausruhen. (sollte)",
                  ["sollte", "solltest", "sollen"], 0, "er : sollte."),
              qcm("Wir ___ Sport machen. (sollten)",
                  ["sollten", "solltest", "sollte"], 0, "wir : sollten."),
              qcm("Sie ___ sich impfen lassen. (sollten)",
                  ["sollten", "solltest", "sollte"], 0, "Sie : sollten."),
              qcm("Ihr ___ vorsichtig sein. (solltet)",
                  ["solltet", "solltest", "sollten"], 0, "ihr : solltet.")]),
    exercice("u09-l02-ex02", "u09", "u09-l02", "completion",
             "Complétez avec le mot qui convient.",
             [completion("Ich habe ___ . (Fieber)",
                         ["Fieber"], "fièvre."),
              completion("Ich habe ___ . (Halsschmerzen)",
                         ["Halsschmerzen"], "maux de gorge."),
              completion("Ich ___ . (husten)",
                         ["huste"], "toux."),
              completion("Ich ___ mich ___. (ausruhen)",
                         ["ruhe", "aus"], "repos.")]),
    exercice("u09-l02-ex03", "u09", "u09-l02", "ordre",
             "Remettez les mots dans l'ordre.",
             [ordre("sie / sollten / mehr / Wasser / trinken",
                    ["Sie sollten mehr Wasser trinken."], "conseil."),
              ordre("ich / habe / Halsschmerzen",
                    ["Ich habe Halsschmerzen."], "symptôme."),
              ordre("ich / ruhe / mich / aus",
                    ["Ich ruhe mich aus."], "repos."),
              ordre("sie / sollten / sich / impfen / lassen",
                    ["Sie sollten sich impfen lassen."], "conseil.")]),
    exercice("u09-l02-ex04", "u09", "u09-l02", "traduction-de-fr",
             "Traduisez en français.",
             [traduction("Sie sollten mehr Wasser trinken.",
                         ["Vous devriez boire plus d'eau."], "conseil."),
              traduction("Ich habe Fieber und Halsschmerzen.",
                         ["J'ai de la fièvre et mal à la gorge."], "symptômes."),
              traduction("Ich nehme die Tablette nach dem Essen.",
                         ["Je prends le comprimé après le repas."], "moment.")]),
    exercice("u09-l02-ex05", "u09", "u09-l02", "traduction-fr-de",
             "Traduisez en allemand.",
             [traduction("Je devrais me reposer.",
                         ["Ich sollte mich ausruhen.", "Ich sollte mich ausruhen"],
                         "conseil."),
              traduction("J'ai mal à la gorge.",
                         ["Ich habe Halsschmerzen.", "Ich habe Halsschmerzen"],
                         "symptôme."),
              traduction("Vous devriez vous faire vacciner.",
                         ["Sie sollten sich impfen lassen.",
                          "Sie sollten sich impfen lassen"], "conseil.")]),
    exercice("u09-l02-ex06", "u09", "u09-l02", "comprehension-ecrite",
             "Lisez l'ordonnance et répondez.",
             [qcm("Texte : « Rezept: dreimal täglich eine Tablette, nach dem Essen, für eine Woche. » — Combien de fois par jour ?",
                  ["Trois fois", "Deux fois", "Une fois"], 0, "dreimal."),
              qcm("Quand prendre le comprimé ?",
                  ["Après le repas", "Avant le repas", "Pendant le repas"], 0,
                  "nach dem Essen."),
              qcm("Combien de temps ?", ["Une semaine", "Deux semaines", "Un mois"], 0,
                  "für eine Woche.")]),
    exercice("u09-l02-ex07", "u09", "u09-l02", "comprehension-orale",
             "Écoute indicative : recopiez la phrase entendue.",
             [dictee("Écoute : « Ich habe Fieber. »",
                     ["Ich habe Fieber.", "Ich habe Fieber"], "fièvre."),
              dictee("Écoute : « Sie sollten sich ausruhen. »",
                     ["Sie sollten sich ausruhen.", "Sie sollten sich ausruhen"],
                     "conseil."),
              dictee("Écoute : « Dreimal täglich. »",
                     ["Dreimal täglich.", "Dreimal täglich"], "fréquence.")]),
    exercice("u09-l03-ex01", "u09", "u09-l03", "dialogue-complet",
             "Complétez le dialogue.",
             [completion("Ich ___ einen Termin machen. (möchte)",
                         ["möchte"], "souhait."),
              completion("___ fehlt Ihnen? (Was)",
                         ["Was"], "question."),
              completion("Ich habe ___ und ___. (Halsschmerzen / Husten)",
                         ["Halsschmerzen", "Husten"], "symptômes."),
              completion("Sie sollten sich ___ . (ausruhen)",
                         ["ausruhen"], "conseil.")]),
    exercice("u09-l03-ex02", "u09", "u09-l03", "expression-ecrite",
             "Écrivez un message pour prendre rendez-vous chez le médecin.",
             [production("Écrivez un message au cabinet : rendez-vous, symptômes.",
                         "Guten Tag, ich möchte einen Termin machen. Ich habe … . Wann passt es?",
                         ["ich möchte einen termin machen", "ich habe"],
                         "Utilisez sollte pour décrire vos symptômes.",
                         "Relisez.")]),
    exercice("u09-l03-ex03", "u09", "u09-l03", "expression-orale",
             "Préparez une présentation orale sur vos habitudes de santé.",
             [production("Présentez vos habitudes : nourriture, sport, sommeil.",
                         "Ich esse … . Ich mache … . Ich schlafe … .",
                         ["ich esse", "ich mache", "ich schlafe"],
                         "Utilisez oft/selten/mehr/weniger.",
                         "Parlez lentement.")]),
    exercice("u09-l03-ex04", "u09", "u09-l03", "mise-en-situation",
             "Mise en situation : donnez des conseils à un ami malade.",
             [production("Donnez des conseils à un ami qui a de la fièvre.",
                         "Du solltest … . Sie sollten … .",
                         ["du solltest", "sie sollten", "arzt"],
                         "Utilisez sollte + infinitif.",
                         "Jouez la scène.")]),
    exercice("u09-l03-ex05", "u09", "u09-l03", "mini-evaluation",
             "Mini-évaluation de l'unité 9.",
             [qcm("Choisissez la phrase correcte.",
                  ["Du solltest dich ausruhen.", "Du solltest du dich ausruhen.",
                   "Du sollst dich ausruhen."], 0, "conseil : sollte."),
              qcm("« Ich habe ___ . » (maux de gorge)",
                  ["Halsschmerzen", "Halsschmerz", "Hals"], 0, "pluriel."),
              completion("Sie sollten mehr ___ trinken. (Wasser)",
                         ["Wasser"], "boire."),
              traduction("Prenez le médicament trois fois par jour.",
                         ["Nehmen Sie das Medikament dreimal täglich.",
                          "Nehmen Sie das Medikament dreimal täglich"], "fréquence."),
              qcm("« Es wird empfohlen, … » est :",
                  ["une recommandation officielle", "un conseil personnel",
                   "un refus"], 0, "passif.")]),
]

MODULE = [module(
    cle=CLE, numero=9, genre="unite",
    titre_de="Gesund leben", titre_fr="Vivre en bonne santé",
    resume_fr=(
        "Comprendre les informations de santé, prendre rendez-vous chez le "
        "médecin, comprendre une ordonnance et parler de ses habitudes de vie. "
        "Grammaire : sollte + Infinitiv."
    ),
    objectifs=[
        "Comprendre les informations de santé.",
        "Prendre rendez-vous chez le médecin.",
        "Comprendre une ordonnance et les informations importantes.",
        "Parler de ses habitudes de vie et donner un conseil de santé.",
    ],
    grammaire=("sollte + Infinitiv"),
    lecons=LEÇONS, exercices=EXERCICES, couvre="9",
)]

EVALUATION = {
    "cle": f"{CLE}-eval", "module_cle": CLE, "genre": "unite",
    "titre": "Évaluation unité 9 — Gesund leben",
    "consigne": "Quatre compétences. HÖREN et LESEN sont corrigés automatiquement ; SCHREIBEN et SPRECHEN reçoivent une correction indicatif.",
    "parties": [
        {"competence": "HOREN", "titre": "HÖREN — écouter et comprendre",
         "questions": [
             dictee("Écoute : « Ich habe Fieber. »",
                    ["Ich habe Fieber.", "Ich habe Fieber"], "fièvre."),
             dictee("Écoute : « Sie sollten sich ausruhen. »",
                    ["Sie sollten sich ausruhen.", "Sie sollten sich ausruhen"],
                    "conseil."),
             qcm("Écoute : que signifie « Halsschmerzen » ?",
                 ["maux de gorge", "maux de tête", "toux"], 0, "maux de gorge."),
         ]},
        {"competence": "LESEN", "titre": "LESEN — lire et comprendre",
         "questions": [
             qcm("Texte : « Rezept: dreimal täglich eine Tablette, nach dem Essen. » — Quelle est la fréquence ?",
                 ["Trois fois par jour", "Deux fois", "Une fois"], 0, "dreimal."),
             qcm("Que signifie « Sie sollten sich impfen lassen » ?",
                 ["Vous devriez vous faire vacciner", "Vous êtes vacciné",
                  "Vous ne devez pas vous faire vacciner"], 0, "conseil."),
         ]},
        {"competence": "SCHREIBEN", "titre": "SCHREIBEN — écrire",
         "questions": [
             production("Écrivez un message pour prendre rendez-vous et décrire vos symptômes.",
                       "Guten Tag, ich möchte einen Termin machen. Ich habe … . Was soll ich tun?",
                       ["ich möchte einen termin machen", "ich habe", "soll"],
                       "Utilisez sollte.",
                       "Relisez."),
         ]},
        {"competence": "SPRECHEN", "titre": "SPRECHEN — parler",
         "questions": [
             production("Donnez deux conseils pour rester en bonne santé.",
                       "Sie sollten … . Sie sollten auch … .",
                       ["sie sollten"],
                       "Utilisez sollte + infinitif.",
                       "Enregistrez-vous si possible."),
         ]},
    ],
}
