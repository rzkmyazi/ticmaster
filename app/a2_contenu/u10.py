# -*- coding: utf-8 -*-
"""Unité 10 — ARBEITSSUCHE (Recherche d'emploi).

Thème du manuel : la recherche d'emploi.
Objectifs : parler de sa candidature · rédiger une candidature · écrire une
lettre de motivation · comprendre une offre d'emploi · écrire un CV · parler de
ses points forts · faire un entretien d'embauche (simulé) · poser des questions
indirectes avec ob.

Grammaire du sommaire : Konjunktiv II würde gern(e) · indirekte Fragen mit ob
+ Station 3 (Pflegeberufe, DTZ Schreiben).

**Contenu original.**
"""
from __future__ import annotations

from ._util import (appariement, completion, dialogue, dictee, exercice, grammaire,
                    lecon, module, mot, ordre, production, qcm, traduction)

CLE = "u10"

LEÇONS = [
    lecon(
        cle=f"{CLE}-l01", ordre=1, minutes=30,
        titre_de="Stellenanzeigen lesen",
        titre_fr="Lire les offres d'emploi",
        objectifs=[
            "Comprendre une offre d'emploi.",
            "Reconnaître les conditions et les tâches.",
            "Employer le conditionnel würde gern(e).",
        ],
        intro=(
            "Une **Stellenanzeige** (annonce d'emploi) donne des informations "
            "précises : **die Stelle** (poste), **die Aufgaben** (tâches), **die "
            "Anforderungen** (exigences), **die Bewerbungsfrist** (date limite de "
            "candidature). Pour dire « je voudrais postuler » : **Ich würde gern "
            "bewerben.**"
        ),
        grammaire=[
            grammaire(
                titre="1. würde gern(e) : le conditionnel de politesse",
                texte=(
                    "**würde** est le conditionnel de **werden** et exprime un "
                    "souhait atténué : **Ich würde gern eine Stelle suchen.** "
                    "(Je voudrais chercher un poste). On l'emploie avec **gern** "
                    "ou **gerne**.\n\n"
                    "Formes : **ich würde**, **du würdest**, **er/sie/es "
                    "würde**, **wir würden**, **ihr würdet**, **sie/Sie "
                    "würden**. L'infinitif est à la fin : **Ich würde gern bei "
                    "Ihnen arbeiten.**"
                ),
                tableau={
                    "entetes": ["Sujet", "Forme", "Exemple"],
                    "lignes": [
                        ["ich", "würde", "Ich würde gern bewerben."],
                        ["du", "würdest", "Du würdest gern arbeiten."],
                        ["er/sie/es", "würde", "Er würde gern lernen."],
                        ["wir", "würden", "Wir würden gern kommen."],
                        ["ihr", "würdet", "Ihr würdet gern wissen."],
                        ["Sie", "würden", "Sie würden gern arbeiten."],
                    ],
                },
                exemples=[
                    ["Ich würde gern bei Ihnen arbeiten.", "Je voudrais travailler chez vous.",
                     "souhait"],
                    ["Du würdest gern einen Kurs machen.",
                     "Tu voudrais suivre un cours.", "souhait"],
                    ["Wir würden gern mehr Informationen haben.",
                     "Nous voudrions avoir plus d'informations.", "souhait"],
                    ["Er würde gern eine Ausbildung beginnen.",
                     "Il voudrait commencer une formation.", "souhait"],
                    ["Sie würden gern mit uns reden.", "Vous voudriez nous parler.",
                     "souhait"],
                ],
                erreurs=[
                    ["Ich würde gerne bei Ihnen arbeiten.", "Ich würde gern bei Ihnen arbeiten.",
                     "gern ou gerne, sans infinitif à tort."],
                    ["Ich würde gern ich arbeite bei Ihnen.",
                     "Ich würde gern bei Ihnen arbeiten.", "un seul verbe."],
                ],
                comparaison=(
                    "En français, « je voudrais » est le conditionnel de vouloir. "
                    "L'allemand emploie würde + infinitif (conditionnel de "
                    "werden) avec gern."
                ),
                conseil="würde gern(e) + infinitif à la fin = souhait atténué.",
            ),
            grammaire(
                titre="2. Comprendre une offre d'emploi",
                texte=(
                    "Offre : **die Stellenanzeige**, **die Stelle** (poste), "
                    "**der Arbeitgeber** (employeur), **die Aufgaben** (tâches), "
                    "**die Anforderungen** (exigences), **die Bewerbungsfrist** "
                    "(date limite). Verbes : **sich bewerben um** (+accusatif), "
                    "**stbernieren** (postuler), **voraussetzen** (exiger)."
                ),
                tableau={
                    "entetes": ["Élément", "Allemand"],
                    "lignes": [
                        ["poste", "die Stelle"],
                        ["annonce", "die Stellenanzeige"],
                        ["employeur", "der Arbeitgeber"],
                        ["tâches", "die Aufgaben"],
                        ["exigences", "die Anforderungen"],
                        ["date limite", "die Bewerbungsfrist"],
                    ],
                },
                exemples=[
                    ["Die Stellenanzeige ist im Internet.",
                     "L'annonce est sur internet.", "Anzeige"],
                    ["Wir suchen eine Stelle als Verkäuferin.",
                     "Nous cherchons un poste de vendeuse.", "Stelle"],
                    ["Der Arbeitgeber ist in Berlin.", "L'employeur est à Berlin.",
                     "Arbeitgeber"],
                    ["Die Aufgaben sind klar.", "Les tâches sont claires.", "Aufgaben"],
                    ["Die Bewerbungsfrist ist am 30. Juni.",
                     "La date limite est le 30 juin.", "Frist"],
                ],
                erreurs=[
                    ["Ich bewerbe mich um die Stelle.", "Ich bewerbe mich um die Stelle.",
                     "correct : sich bewerben um + accusatif."],
                ],
                conseil="Repérez : Stelle, Aufgaben, Anforderungen, Frist.",
            ),
        ],
        vocabulaire=[
            mot("die Stellenanzeige (die Stellenanzeigen)", "l'annonce d'emploi",
                "Die Anzeige ist neu.", "L'annonce est nouvelle."),
            mot("die Stelle (die Stellen)", "le poste", "Die Stelle ist frei.",
                "Le poste est libre."),
            mot("der Arbeitgeber (die Arbeitgeber)", "l'employeur",
                "Der Arbeitgeber ist nett.", "L'employeur est gentil."),
            mot("die Aufgabe (die Aufgaben)", "la tâche", "Die Aufgaben sind klar.",
                "Les tâches sont claires."),
            mot("die Anforderung (die Anforderungen)", "l'exigence",
                "Die Anforderungen sind hoch.", "Les exigences sont élevées."),
            mot("die Bewerbung (die Bewerbungen)", "la candidature",
                "Die Bewerbung ist fertig.", "La candidature est prête."),
            mot("der Lebenslauf (die Lebensläufe)", "le CV", "Der Lebenslauf ist kurz.",
                "Le CV est court."),
            mot("das Anschreiben (die Anschreiben)", "la lettre de motivation",
                "Das Anschreiben ist gut.", "La lettre est bonne."),
            mot("der Arbeitnehmer (die Arbeitnehmer)", "l'employé",
                "Der Arbeitnehmer ist fleißig.", "L'employé est appliqué."),
            mot("die Teilzeit (sans pluriel)", "le temps partiel", "Ich arbeite Teilzeit.",
                "Je travaille à temps partiel."),
            mot("sich bewerben um + Akkusativ", "postuler à",
                "Ich bewerbe mich um die Stelle.", "Je postule au poste."),
            mot("verdienen", "gagner (de l'argent)", "Ich verdiene 1000 Euro.",
                "Je gagne 1000 euros."),
            mot("stellen", "poser, offrir", "Der Chef stellt Fragen.",
                "Le chef pose des questions."),
            mot("passen zu", "convenir à", "Das passt zu mir.", "Ça me convient."),
            mot("fleißig", "appliqué, travailleur", "Sie ist sehr fleißig.",
                "Elle est très appliquée."),
        ],
        dialogues=[
            dialogue(
                titre="Eine Stellenanzeige lesen",
                presentation="Jonas lit une offre d'emploi à sa sœur.",
                situation="À la maison, un soir.",
                lignes=[
                    ("Jonas", "Hier ist eine Stellenanzeige: Verkäuferin gesucht, Teilzeit, ab sofort.",
                     "Voici une annonce : vendeuse recherchée, temps partiel, dès maintenant."),
                    ("Amina", "Was sind die Anforderungen?", "Quelles sont les exigences ?"),
                    ("Jonas", "Man braucht Deutsch und Erfahrung.", "Il faut l'allemand et de l'expérience."),
                    ("Amina", "Was sind die Aufgaben?",
                     "Quelles sont les tâches ?"),
                    ("Jonas", "Man hilft den Kunden und man räumt die Regale auf.",
                     "On aide les clients et on range les étagères."),
                    ("Amina", "Ich würde gern bewerben.",
                     "Je voudrais postuler."),
                ],
                explications=[
                    {"expression": "ab sofort", "sens": "dès maintenant",
                     "note": "moment."},
                    {"expression": "räumt die Regale auf",
                     "sens": "range les étagères", "note": "aufräumen, séparable."},
                ],
                prononciation=[
                    {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "Zeit", "mein"]},
                ],
            ),
            dialogue(
                titre="Über eine Stelle sprechen",
                presentation="Amina demande des informations à un employeur.",
                situation="Au téléphone, un mardi.",
                lignes=[
                    ("Amina", "Guten Tag, ich habe Ihre Stellenanzeige gelesen. Können Sie mir mehr sagen?",
                     "Bonjour, j'ai lu votre annonce. Pouvez-vous m'en dire plus ?"),
                    ("Arbeitgeber", "Natürlich. Wir suchen einen Verkäufer.",
                     "Bien sûr. Nous cherchons un vendeur."),
                    ("Amina", "Was sind die Aufgaben?", "Quelles sont les tâches ?"),
                    ("Arbeitgeber", "Sie helfen den Kunden und Sie verkaufen.",
                     "Vous aidez les clients et vous vendez."),
                    ("Amina", "Ich würde gern wissen, ob Erfahrung nötig ist.",
                     "Je voudrais savoir si l'expérience est nécessaire."),
                    ("Arbeitgeber", "Ja, Erfahrung ist nötig.", "Oui, l'expérience est nécessaire."),
                ],
                explications=[
                    {"expression": "Ich würde gern wissen, ob …",
                     "sens": "je voudrais savoir si…",
                     "note": "indirekte Frage mit ob + verbe à la fin."},
                    {"expression": "nötig", "sens": "nécessaire", "note": "adjectif."},
                ],
                prononciation=[
                    {"son": "ö", "explication": "eu fermé.", "exemples": ["können", "schön", "hören"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ü", "explication": "« u » arrondi.", "exemples": ["würde", "für", "müssen"]},
        ],
        erreurs=[
            ["Ich würde gern ich arbeite.", "Ich würde gern arbeiten.", "un seul verbe."],
            ["Ich bewerbe mich für die Stelle.", "Ich bewerbe mich um die Stelle.",
             "sich bewerben um + acc."],
        ],
        resume=(
            "Offre d'emploi : Stellenanzeige, Stelle, Aufgaben, Anforderungen, "
            "Bewerbungsfrist. Souhait atténué : würde gern(e) + infinitif. "
            "Candidater : sich bewerben um + accusatif."
        ),
        essentiel=[
            "würde gern(e) + infinitif à la fin.",
            "Vocabulaire d'une annonce : Stelle, Aufgaben, Anforderungen.",
            "sich bewerben um + accusatif.",
            "Lebenslauf, Anschreiben, Bewerbung.",
        ],
        expressions=[
            "Ich würde gern bewerben. — Je voudrais postuler.",
            "Was sind die Aufgaben ? — Quelles sont les tâches ?",
            "Was sind die Anforderungen ? — Quelles sont les exigences ?",
            "Ich bewerbe mich um die Stelle. — Je postule au poste.",
        ],
    ),
    lecon(
        cle=f"{CLE}-l02", ordre=2, minutes=30,
        titre_de="Indirekte Fragen mit ob",
        titre_fr="Les questions indirectes avec ob",
        objectifs=[
            "Former des questions indirectes avec ob.",
            "Parler de sa candidature.",
            "Comprendre un entretien.",
        ],
        intro=(
            "Pour demander poliment « savez-vous **si**… ? », l'allemand emploie "
            "**ob** + verbe à la fin : **Ich weiß nicht, ob ich die Stelle "
            "bekomme.** C'est l'équivalent allemand du « si » français, pas du "
            "« que »."
        ),
        grammaire=[
            grammaire(
                titre="1. Les questions indirectes avec ob",
                texte=(
                    "**ob** introduit une question indirecte oui/non : **Können "
                    "Sie mir sagen, ob die Stelle noch frei ist?** (Pouvez-vous "
                    "me dire si le poste est encore libre ?). Le verbe conjugué "
                    "est **à la fin** de la subordonnée.\n\n"
                    "Comparer : question directe **Ist die Stelle frei?** → "
                    "indirecte **…, ob die Stelle frei ist.**"
                ),
                tableau={
                    "entetes": ["Élément", "Exemple"],
                    "lignes": [
                        ["question directe", "Ist die Stelle frei?"],
                        ["question indirecte", "…, ob die Stelle frei ist."],
                        ["verbe", "à la fin"],
                        ["particule", "ob"],
                    ],
                },
                exemples=[
                    ["Ich weiß nicht, ob ich die Stelle bekomme.",
                     "Je ne sais pas si j'obtiens le poste.", "ob + verbe à la fin"],
                    ["Können Sie mir sagen, ob die Stelle noch frei ist?",
                     "Pouvez-vous me dire si le poste est encore libre ?", "politesse"],
                    ["Ich frage mich, ob Erfahrung nötig ist.",
                     "Je me demande si l'expérience est nécessaire.", "ob"],
                    ["Er möchte wissen, ob Sie morgen kommen können.",
                     "Il veut savoir si vous pouvez venir demain.", "ob"],
                    ["Sagen Sie mir bitte, ob das Gehalt stimmt.",
                     "Dites-moi si le salaire convient.", "ob"],
                ],
                erreurs=[
                    ["Ich weiß nicht, ob ich die Stelle bekomme.",
                     "Ich weiß nicht, ob ich die Stelle bekomme.", "correct."],
                    ["Ich weiß nicht, ob ich bekomme die Stelle.",
                     "Ich weiß nicht, ob ich die Stelle bekomme.",
                     "verbe à la fin après ob."],
                ],
                comparaison=(
                    "En français, « si » a une place fixe et le verbe suit "
                    "normalement. L'allemand place le verbe à la fin de la "
                    "proposition."
                ),
                conseil="ob + sujet + … + verbe à la fin.",
            ),
            grammaire(
                titre="2. Parler de sa candidature",
                texte=(
                    "Vocabulaire de la candidature : **der Lebenslauf** (CV), "
                    "**das Anschreiben** (lettre de motivation), **die "
                    "Bewerbungsmappe** (dossier), **das Vorstellungsgespräch** "
                    "(entretien), **die Qualifikation** (qualification), **die "
                    "Erfahrung** (expérience), **die Stärken** (points forts). "
                    "Verbes : **bewerben** (postuler), **einladen** (inviter), "
                    "**absagen** (refuser), **zusagen** (accepter)."
                ),
                tableau={
                    "entetes": ["Terme", "Allemand"],
                    "lignes": [
                        ["CV", "der Lebenslauf"],
                        ["lettre", "das Anschreiben"],
                        ["dossier", "die Bewerbungsmappe"],
                        ["entretien", "das Vorstellungsgespräch"],
                        ["qualification", "die Qualifikation"],
                        ["point fort", "die Stärke"],
                    ],
                },
                exemples=[
                    ["Der Lebenslauf ist kurz.", "Le CV est court.", "Lebenslauf"],
                    ["Das Anschreiben ist gut geschrieben.",
                     "La lettre est bien écrite.", "Anschreiben"],
                    ["Ich bringe meine Bewerbungsmappe mit.",
                     "J'apporte mon dossier.", "Mappe"],
                    ["Das Vorstellungsgespräch ist morgen.",
                     "L'entretien est demain.", "Vorstellungsgespräch"],
                    ["Meine Stärken sind Deutsch und Erfahrung.",
                     "Mes points forts sont l'allemand et l'expérience.", "Stärken"],
                ],
                erreurs=[
                    ["Das Vorstellungsgespräch ist morgen.",
                     "Das Vorstellungsgespräch ist morgen.", "correct."],
                ],
                conseil="Lebenslauf + Anschreiben + Mappe = la candidature.",
            ),
        ],
        vocabulaire=[
            mot("der Lebenslauf (die Lebensläufe)", "le CV", "Der Lebenslauf ist kurz.",
                "Le CV est court."),
            mot("das Anschreiben (die Anschreiben)", "la lettre de motivation",
                "Das Anschreiben ist gut.", "La lettre est bonne."),
            mot("die Bewerbungsmappe (die Bewerbungsmapen)", "le dossier de candidature",
                "Die Mappe ist fertig.", "Le dossier est prêt."),
            mot("das Vorstellungsgespräch (die Vorstellungsgespräche)", "l'entretien",
                "Das Gespräch ist um zehn.", "L'entretien est à dix heures."),
            mot("die Qualifikation (die Qualifikationen)", "la qualification",
                "Die Qualifikation ist gut.", "La qualification est bonne."),
            mot("die Erfahrung (die Erfahrungen)", "l'expérience",
                "Ich habe Erfahrung.", "J'ai de l'expérience."),
            mot("die Stärke (die Stärken)", "le point fort", "Meine Stärke ist Deutsch.",
                "Mon point fort est l'allemand."),
            mot("die Schwäche (die Schwächen)", "le point faible",
                "Meine Schwäche ist schnell sprechen.", "Mon point faible est de parler vite."),
            mot("die Bewerbung (die Bewerbungen)", "la candidature",
                "Die Bewerbung ist fertig.", "La candidature est prête."),
            mot("der Verdienst (die Verdienste)", "le salaire", "Der Verdienst ist gut.",
                "Le salaire est bon."),
            mot("sich bewerben", "postuler", "Ich bewerbe mich.", "Je postule."),
            mot("zusagen", "accepter", "Ich sage zu.", "J'accepte."),
            mot("absagen", "refuser", "Ich sage ab.", "Je refuse."),
            mot("einladen", "inviter", "Sie laden mich ein.", "Ils m'invitent."),
            mot("fragen", "demander", "Ich frage.", "Je demande."),
        ],
        dialogues=[
            dialogue(
                titre="Ein Vorstellungsgespräch",
                presentation="Amina se présente à un entretien.",
                situation="Dans une entreprise, un vendredi.",
                lignes=[
                    ("Arbeitgeber", "Guten Tag, Frau Rasoanaivo. Bitte nehmen Sie Platz.",
                     "Bonjour, Mme Rasoanaivo. Je vous en prie, asseyez-vous."),
                    ("Amina", "Danke. Ich freue mich auf das Gespräch.",
                     "Merci. Je me réjouis de l'entretien."),
                    ("Arbeitgeber", "Was sind Ihre Stärken?",
                     "Quels sont vos points forts ?"),
                    ("Amina", "Ich bin fleißig, und ich spreche Deutsch.",
                     "Je suis appliquée et je parle allemand."),
                    ("Arbeitgeber", "Möchten Sie wissen, ob die Stelle Teilzeit ist?",
                     "Voulez-vous savoir si le poste est à temps partiel ?"),
                    ("Amina", "Ja, gern. Und ich würde gern wissen, wann ich anfangen kann.",
                     "Oui, volontiers. Et je voudrais savoir quand je peux commencer."),
                ],
                explications=[
                    {"expression": "Bitte nehmen Sie Platz.",
                     "sens": "je vous en prie, asseyez-vous",
                     "note": "formule de politesse."},
                    {"expression": "Ich freue mich auf …",
                     "sens": "je me réjouis de…",
                     "note": "sich freuen auf + acc."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux.", "exemples": ["ich", "auch", "durch"]},
                ],
            ),
            dialogue(
                titre="Über die Stelle fragen",
                presentation="Jonas pose des questions sur un poste.",
                situation="Au téléphone avec une agence.",
                lignes=[
                    ("Jonas", "Können Sie mir sagen, ob die Stelle noch frei ist?",
                     "Pouvez-vous me dire si le poste est encore libre ?"),
                    ("Agentur", "Ja, die Stelle ist noch frei.",
                     "Oui, le poste est encore libre."),
                    ("Jonas", "Ich würde gern wissen, ob Erfahrung nötig ist.",
                     "Je voudrais savoir si l'expérience est nécessaire."),
                    ("Agentur", "Ja, Erfahrung ist wichtig.", "Oui, l'expérience est importante."),
                    ("Jonas", "Verstehe. Ich bewerbe mich um die Stelle.",
                     "Je comprends. Je postule au poste."),
                    ("Agentur", "Schicken Sie uns Ihren Lebenslauf.",
                     "Envoyez-nous votre CV."),
                ],
                explications=[
                    {"expression": "ob die Stelle noch frei ist",
                     "sens": "si le poste est encore libre",
                     "note": "ob + verbe à la fin."},
                    {"expression": "Schicken Sie uns …",
                     "sens": "envoyez-nous…", "note": "impératif formel."},
                ],
                prononciation=[
                    {"son": "ie", "explication": "« i » long.", "exemples": ["viel", "Tier", "mir"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "au", "explication": "« aou ».", "exemples": ["auch", "Haus", "drauf"]},
        ],
        erreurs=[
            ["Ich weiß nicht, ob ich bekomme die Stelle.",
             "Ich weiß nicht, ob ich die Stelle bekomme.", "verbe à la fin."],
            ["Ich bewerbe mich für die Stelle.", "Ich bewerbe mich um die Stelle.",
             "um + acc."],
        ],
        resume=(
            "Questions indirectes : ob + sujet + … + verbe à la fin. Candidature : "
            "Lebenslauf, Anschreiben, Vorstellungsgespräch. Souhait : würde gern "
            "+ infinitif. Postuler : sich bewerben um + accusatif."
        ),
        essentiel=[
            "ob + verbe à la fin.",
            "würde gern(e) + infinitif.",
            "Vocabulaire : Lebenslauf, Anschreiben, Vorstellungsgespräch.",
            "Stärken und Schwächen.",
        ],
        expressions=[
            "Ich weiß nicht, ob … — Je ne sais pas si…",
            "Können Sie mir sagen, ob … ? — Pouvez-vous me dire si… ?",
            "Ich würde gern wissen, ob … — Je voudrais savoir si…",
            "Was sind Ihre Stärken ? — Quels sont vos points forts ?",
        ],
    ),
    lecon(
        cle=f"{CLE}-l03", ordre=3, minutes=30,
        titre_de="Bewerbung und Vorstellungsgespräch",
        titre_fr="Candidature et entretien",
        objectifs=[
            "Rédiger une courte lettre de motivation.",
            "Préparer un entretien.",
            "Employer les verbes de l'entretien.",
        ],
        intro=(
            "Une candidature réussie : un **Lebenslauf** clair et un "
            "**Anschreiben** court. L'entretien demande des réponses simples : "
            "qui je suis, ce que je sais faire, ce que je veux apprendre."
        ),
        grammaire=[
            grammaire(
                titre="1. Rédiger une lettre de motivation",
                texte=(
                    "Structure : **Sehr geehrte/r …,** (formule), **ich bewerbe "
                    "mich um die Stelle als …** (candidature), **ich habe "
                    "Erfahrung in …** (expérience), **meine Stärken sind …** "
                    "(points forts), **ich freue mich auf Ihre Antwort** "
                    "(attente), **Mit freundlichen Grüßen** (salutation)."
                ),
                tableau={
                    "entetes": ["Partie", "Formule"],
                    "lignes": [
                        ["formule", "Sehr geehrte Frau …,"],
                        ["candidature", "Ich bewerbe mich um die Stelle als …"],
                        ["expérience", "Ich habe Erfahrung in …"],
                        ["points forts", "Meine Stärken sind …"],
                        ["attente", "Ich freue mich auf Ihre Antwort."],
                        ["salutation", "Mit freundlichen Grüßen"],
                    ],
                },
                exemples=[
                    ["Sehr geehrte Frau Klein, ich bewerbe mich um die Stelle als Verkäuferin.",
                     "Chère Mme Klein, je postule au poste de vendeuse.", "début"],
                    ["Ich habe Erfahrung im Verkauf.",
                     "J'ai de l'expérience dans la vente.", "expérience"],
                    ["Meine Stärken sind Deutsch und Freundlichkeit.",
                     "Mes points forts sont l'allemand et l'amabilité.", "points forts"],
                    ["Ich freue mich auf Ihre Antwort.", "J'attends votre réponse avec impatience.",
                     "attente"],
                    ["Mit freundlichen Grüßen, Amina Rasoanaivo",
                     "Cordialement, Amina Rasoanaivo", "fin"],
                ],
                erreurs=[
                    ["Sehr geehrte Frau Klein, ich bewerbe mich um die Stelle als Verkäuferin.",
                     "Sehr geehrte Frau Klein, ich bewerbe mich um die Stelle als Verkäuferin.",
                     "correct."],
                ],
                conseil="Six formules : formule, candidature, expérience, forces, attente, salutation.",
            ),
            grammaire(
                titre="2. Parler de ses expériences et de ses forces",
                texte=(
                    "Pour l'entretien : **Ich bin fleißig**, **Ich lerne schnell**, "
                    "**Ich arbeite gern im Team**, **Ich habe Erfahrung in …**, "
                    "**Ich möchte mich weiterbilden**. Adjectifs : **fleißig** "
                    "(appliqué), **zuverlässig** (fiable), **pünktlich** "
                    "(ponctuel), **geduldig** (patient), **kreativ** (créatif)."
                ),
                tableau={
                    "entetes": ["Qualité", "Allemand"],
                    "lignes": [
                        ["appliqué", "fleißig"],
                        ["fiable", "zuverlässig"],
                        ["ponctuel", "pünktlich"],
                        ["patient", "geduldig"],
                        ["créatif", "kreativ"],
                        ["motivé", "motiviert"],
                    ],
                },
                exemples=[
                    ["Ich bin fleißig und zuverlässig.", "Je suis appliqué et fiable.",
                     "qualités"],
                    ["Ich lerne schnell.", "J'apprends vite.", "qualité"],
                    ["Ich arbeite gern im Team.", "J'aime travailler en équipe.",
                     "qualité"],
                    ["Ich bin pünktlich.", "Je suis ponctuel.", "qualité"],
                    ["Ich möchte mich weiterbilden.", "Je veux me former.", "objectif"],
                ],
                erreurs=[
                    ["Ich bin fleißig.", "Ich bin fleißig.", "correct."],
                ],
                conseil="Trois qualités + une expérience = un entretien simple.",
            ),
        ],
        vocabulaire=[
            mot("der Lebenslauf (die Lebensläufe)", "le CV", "Der Lebenslauf ist kurz.",
                "Le CV est court."),
            mot("das Anschreiben (die Anschreiben)", "la lettre de motivation",
                "Das Anschreiben ist gut.", "La lettre est bonne."),
            mot("das Vorstellungsgespräch (die Vorstellungsgespräche)", "l'entretien",
                "Das Gespräch ist morgen.", "L'entretien est demain."),
            mot("die Erfahrung (die Erfahrungen)", "l'expérience",
                "Ich habe Erfahrung.", "J'ai de l'expérience."),
            mot("die Stärke (die Stärken)", "le point fort", "Meine Stärke ist Deutsch.",
                "Mon point fort est l'allemand."),
            mot("die Schwäche (die Schwächen)", "le point faible",
                "Meine Schwäche ist schnell sprechen.", "Mon point faible est de parler vite."),
            mot("die Bewerbung (die Bewerbungen)", "la candidature",
                "Die Bewerbung ist fertig.", "La candidature est prête."),
            mot("der Verdienst (die Verdienste)", "le salaire", "Der Verdienst ist gut.",
                "Le salaire est bon."),
            mot("die Teilzeit (sans pluriel)", "le temps partiel", "Ich arbeite Teilzeit.",
                "Je travaille à temps partiel."),
            mot("das Team (die Teams)", "l'équipe", "Das Team ist nett.", "L'équipe est gentille."),
            mot("fleißig", "appliqué", "Sie ist fleißig.", "Elle est appliquée."),
            mot("zuverlässig", "fiable", "Er ist zuverlässig.", "Il est fiable."),
            mot("pünktlich", "ponctuel", "Ich bin pünktlich.", "Je suis ponctuel."),
            mot("geduldig", "patient", "Sie ist geduldig.", "Elle est patiente."),
            mot("kreativ", "créatif", "Er ist kreativ.", "Il est créatif."),
        ],
        dialogues=[
            dialogue(
                titre="Ein Anschreiben schreiben",
                presentation="Amina prépare sa lettre de motivation.",
                situation="À la maison, un soir.",
                lignes=[
                    ("Amina (Entwurf)", "Sehr geehrte Frau Klein, ich bewerbe mich um die Stelle als Verkäuferin.",
                     "Chère Mme Klein, je postule au poste de vendeuse."),
                    ("Leila (liest)", "Gut. Was schreibst du über deine Erfahrung?",
                     "Bien. Qu'écris-tu sur ton expérience ?"),
                    ("Amina (Entwurf)", "Ich habe Erfahrung im Verkauf. Meine Stärken sind Deutsch und Freundlichkeit.",
                     "J'ai de l'expérience dans la vente. Mes points forts sont l'allemand et l'amabilité."),
                    ("Leila", "Und die Schlussformel?", "Et la formule de fin ?"),
                    ("Amina (Entwurf)", "Ich freue mich auf Ihre Antwort. Mit freundlichen Grüßen.",
                     "J'attends votre réponse. Cordialement."),
                    ("Leila", "Perfekt. Schick es ab!", "Parfait. Envoie-la !"),
                ],
                explications=[
                    {"expression": "Schick es ab!", "sens": "envoie-la !",
                     "note": "abschicken, séparable, impératif."},
                    {"expression": "Meine Stärken sind …",
                     "sens": "mes points forts sont…",
                     "note": "die Stärke, pluriel Stärken."},
                ],
                prononciation=[
                    {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "mein", "Zeit"]},
                ],
            ),
            dialogue(
                titre="Im Vorstellungsgespräch",
                presentation="Jonas répond aux questions d'un entretien.",
                situation="Dans une entreprise, un lundi.",
                lignes=[
                    ("Arbeitgeber", "Erzählen Sie mir etwas über sich.",
                     "Parlez-moi un peu de vous."),
                    ("Jonas", "Ich bin 25, ich lebe in Berlin und ich lerne gern Deutsch.",
                     "J'ai 25 ans, je vis à Berlin et j'aime apprendre l'allemand."),
                    ("Arbeitgeber", "Was sind Ihre Stärken?", "Quels sont vos points forts ?"),
                    ("Jonas", "Ich bin fleißig, zuverlässig und pünktlich.",
                     "Je suis appliqué, fiable et ponctuel."),
                    ("Arbeitgeber", "Warum möchten Sie diese Stelle?",
                     "Pourquoi voulez-vous ce poste ?"),
                    ("Jonas", "Ich würde gern in einem Team arbeiten und mich weiterbilden.",
                     "Je voudrais travailler en équipe et me former."),
                ],
                explications=[
                    {"expression": "Erzählen Sie mir …",
                     "sens": "racontez-moi…",
                     "note": "impératif formel."},
                    {"expression": "Warum möchten Sie … ?",
                     "sens": "pourquoi voulez-vous… ?",
                     "note": "question formelle."},
                ],
                prononciation=[
                    {"son": "ü", "explication": "« u » arrondi.", "exemples": ["würde", "für", "müssen"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ö", "explication": "eu fermé.", "exemples": ["schön", "können", "hören"]},
        ],
        erreurs=[
            ["Ich bewerbe mich für die Stelle.", "Ich bewerbe mich um die Stelle.",
             "um + acc."],
            ["Ich weiß nicht, ob ich bekomme die Stelle.",
             "Ich weiß nicht, ob ich die Stelle bekomme.", "verbe à la fin."],
        ],
        resume=(
            "Candidature : Lebenslauf, Anschreiben, Vorstellungsgespräch. Lettre : "
            "formule, candidature, expérience, forces, attente, salutation. "
            "Entretien : qualités (fleißig, zuverlässig, pünktlich) et motivations."
        ),
        essentiel=[
            "Structure d'une lettre de motivation.",
            "Qualités : fleißig, zuverlässig, pünktlich, geduldig.",
            "Questions indirectes : ob + verbe à la fin.",
            "würde gern(e) + infinitif.",
        ],
        expressions=[
            "Sehr geehrte Frau … — Chère madame…",
            "Ich bewerbe mich um die Stelle als … — Je postule au poste de …",
            "Meine Stärken sind … — Mes points forts sont…",
            "Mit freundlichen Grüßen — Cordialement",
        ],
    ),
]

EXERCICES = [
    exercice("u10-l01-ex01", "u10", "u10-l01", "vocab-de-fr",
             "Reliez chaque mot allemand à sa traduction française.",
             [appariement("", [
                 ["die Stellenanzeige", "l'annonce d'emploi"], ["die Stelle", "le poste"],
                 ["der Arbeitgeber", "l'employeur"], ["die Aufgabe", "la tâche"],
                 ["die Anforderung", "l'exigence"], ["die Bewerbung", "la candidature"],
                 ["der Lebenslauf", "le CV"], ["das Anschreiben", "la lettre"],
                 ["das Vorstellungsgespräch", "l'entretien"], ["die Erfahrung", "l'expérience"],
             ], "Vérifiez l'article.")]),
    exercice("u10-l01-ex02", "u10", "u10-l01", "vocab-fr-de",
             "Reliez chaque mot français à sa traduction allemande.",
             [appariement("", [
                 ["postuler", "sich bewerben"], ["accepter", "zusagen"],
                 ["refuser", "absagen"], ["inviter", "einladen"],
                 ["le point fort", "die Stärke"], ["le point faible", "die Schwäche"],
                 ["la qualification", "die Qualifikation"], ["le salaire", "der Verdienst"],
                 ["le temps partiel", "die Teilzeit"], ["l'équipe", "das Team"],
             ], "Pensez à l'article.")]),
    exercice("u10-l01-ex03", "u10", "u10-l01", "articles-pluriels",
             "Choisissez la forme correcte.",
             [qcm("Die ___ ist im Internet. (Stellenanzeige)",
                  ["Stellenanzeige", "Stellenanzeigen", "Stellenanzeigens"], 0,
                  "singulier : die."),
              qcm("Die ___ sind klar. (Aufgaben)",
                  ["Aufgaben", "Aufgabe", "Aufgabens"], 0, "pluriel."),
              qcm("Der ___ ist nett. (Arbeitgeber)",
                  ["Arbeitgeber", "Arbeitgebers", "Arbeitgebern"], 0, "singulier."),
              qcm("Das ___ ist morgen. (Vorstellungsgespräch)",
                  ["Vorstellungsgespräch", "Vorstellungsgespräche", "Vorstellungsgesprächs"], 0,
                  "singulier : das."),
              qcm("Ich habe ___ . (Erfahrung)",
                  ["Erfahrung", "Erfahrungen", "Erfahrungs"], 0, "singulier.")]),
    exercice("u10-l01-ex04", "u10", "u10-l01", "conjugaison",
             "Conjuguez les verbes au présent.",
             [completion("Ich ___ mich um die Stelle. (bewerben)",
                         ["bewerbe"], "1re personne."),
              completion("Ich ___ gern arbeiten. (werden → würde)",
                         ["würde"], "conditionnel."),
              completion("Ich ___ zu. (zusagen)",
                         ["sage"], "1re personne."),
              completion("Ich ___ ab. (absagen)",
                         ["sage"], "1re personne.")]),
    exercice("u10-l02-ex01", "u10", "u10-l02", "grammaire",
             "Choisissez la forme correcte.",
             [qcm("Ich weiß nicht, ___ ich die Stelle bekomme. (ob)",
                  ["ob", "dass", "weil"], 0, "question indirecte : ob."),
              qcm("Können Sie mir sagen, ___ die Stelle frei ist? (ob)",
                  ["ob", "dass", "weil"], 0, "ob."),
              qcm("Ich ___ gern bewerben. (würde)",
                  ["würde", "werde", "wurde"], 0, "conditionnel."),
              qcm("Du ___ gern arbeiten. (würdest)",
                  ["würdest", "würde", "wirst"], 0, "du : würdest."),
              qcm("Er ___ gern lernen. (würde)",
                  ["würde", "würdest", "wird"], 0, "er : würde.")]),
    exercice("u10-l02-ex02", "u10", "u10-l02", "completion",
             "Complétez avec le mot qui convient.",
             [completion("Ich weiß nicht, ___ ich die Stelle bekomme. (ob)",
                         ["ob"], "ob."),
              completion("Die ___ ist noch frei. (Stelle)",
                         ["Stelle"], "poste."),
              completion("Die ___ sind klar. (Aufgaben)",
                         ["Aufgaben"], "tâches."),
              completion("Ich bewerbe mich ___ die Stelle. (um)",
                         ["um"], "sich bewerben um.")]),
    exercice("u10-l02-ex03", "u10", "u10-l02", "ordre",
             "Remettez les mots dans l'ordre.",
             [ordre("ich / weiß / nicht / ob / ich / die / Stelle / bekomme",
                    ["Ich weiß nicht, ob ich die Stelle bekomme."], "ob."),
              ordre("ich / würde / gern / bewerben",
                    ["Ich würde gern bewerben."], "conditionnel."),
              ordre("sie / laden / mich / ein",
                    ["Sie laden mich ein."], "séparable."),
              ordre("ich / bewerbe / mich / um / die / Stelle",
                    ["Ich bewerbe mich um die Stelle."], "sich bewerben um.")]),
    exercice("u10-l02-ex04", "u10", "u10-l02", "traduction-de-fr",
             "Traduisez en français.",
             [traduction("Ich weiß nicht, ob ich die Stelle bekomme.",
                         ["Je ne sais pas si j'obtiens le poste."], "ob."),
              traduction("Ich würde gern bewerben.",
                         ["Je voudrais postuler."], "conditionnel."),
              traduction("Was sind Ihre Stärken?",
                         ["Quels sont vos points forts ?"], "Stärken.")]),
    exercice("u10-l02-ex05", "u10", "u10-l02", "traduction-fr-de",
             "Traduisez en allemand.",
             [traduction("Je voudrais postuler.",
                         ["Ich würde gern bewerben.", "Ich würde gern bewerben"],
                         "conditionnel."),
              traduction("Je ne sais pas si le poste est libre.",
                         ["Ich weiß nicht, ob die Stelle frei ist.",
                          "Ich weiß nicht, ob die Stelle frei ist"], "ob."),
              traduction("Je postule au poste.",
                         ["Ich bewerbe mich um die Stelle.",
                          "Ich bewerbe mich um die Stelle"], "sich bewerben um.")]),
    exercice("u10-l02-ex06", "u10", "u10-l02", "comprehension-ecrite",
             "Lisez l'offre et répondez.",
             [qcm("Texte : « Verkäuferin gesucht, Teilzeit, ab sofort. Anforderungen: Deutsch, Erfahrung. Bewerbungsfrist: 30. Juni. » — Quel est le type de poste ?",
                  ["Temps partiel", "Temps plein", "Stage"], 0, "Teilzeit."),
              qcm("Quelles sont les exigences ?",
                  ["Allemand et expérience", "Aucune", "Seulement l'allemand"], 0,
                  "Deutsch, Erfahrung."),
              qcm("Quelle est la date limite ?",
                  ["Le 30 juin", "Le 1er juin", "Le 1er juillet"], 0, "Frist.")]),
    exercice("u10-l02-ex07", "u10", "u10-l02", "comprehension-orale",
             "Écoute indicative : recopiez la phrase entendue.",
             [dictee("Écoute : « Ich bewerbe mich um die Stelle. »",
                     ["Ich bewerbe mich um die Stelle.", "Ich bewerbe mich um die Stelle"],
                     "candidature."),
              dictee("Écoute : « Ich würde gern arbeiten. »",
                     ["Ich würde gern arbeiten.", "Ich würde gern arbeiten"],
                     "conditionnel."),
              dictee("Écoute : « Was sind Ihre Stärken? »",
                     ["Was sind Ihre Stärken?", "Was sind Ihre Stärken"],
                     "question.")]),
    exercice("u10-l03-ex01", "u10", "u10-l03", "dialogue-complet",
             "Complétez le dialogue.",
             [completion("Ich weiß nicht, ___ die Stelle frei ist. (ob)",
                         ["ob"], "ob."),
              completion("___ sind Ihre Stärken? (Was)",
                         ["Was"], "question."),
              completion("Ich ___ gern bewerben. (würde)",
                         ["würde"], "conditionnel."),
              completion("Ich ___ mich um die Stelle ___. (bewerben)",
                         ["bewerbe", "um"], "sich bewerben um.")]),
    exercice("u10-l03-ex02", "u10", "u10-l03", "expression-ecrite",
             "Écrivez une courte lettre de motivation.",
             [production("Écrivez une lettre : candidature, expérience, points forts, salutation.",
                         "Sehr geehrte Frau …, ich bewerbe mich um die Stelle als … . Ich habe Erfahrung … . Meine Stärken sind … . Mit freundlichen Grüßen",
                         ["ich bewerbe mich um die stelle als", "erfahrung", "stärken",
                          "mit freundlichen grüßen"],
                         "Utilisez la structure.",
                         "Relisez.")]),
    exercice("u10-l03-ex03", "u10", "u10-l03", "expression-orale",
             "Préparez une présentation orale pour un entretien.",
             [production("Présentez-vous : qui vous êtes, vos forces, vos motivations.",
                         "Ich bin … . Ich bin fleißig und zuverlässig. Ich würde gern … .",
                         ["ich bin", "fleißig", "zuverlässig", "würde gern"],
                         "Utilisez fleißig/zuverlässig.",
                         "Parlez lentement.")]),
    exercice("u10-l03-ex04", "u10", "u10-l03", "mise-en-situation",
             "Mise en situation : entretien d'embauche.",
             [production("Répondez à trois questions d'un entretien.",
                         "Ich bin … . Meine Stärken sind … . Ich würde gern … .",
                         ["ich bin", "stärken", "würde gern"],
                         "Utilisez ob si on vous demande des précisions.",
                         "Jouez la scène.")]),
    exercice("u10-l03-ex05", "u10", "u10-l03", "mini-evaluation",
             "Mini-évaluation de l'unité 10.",
             [qcm("Choisissez la phrase correcte.",
                  ["Ich weiß nicht, ob ich die Stelle bekomme.",
                   "Ich weiß nicht, ob ich bekomme die Stelle.",
                   "Ich weiß nicht, dass ich die Stelle bekomme."], 0, "ob + verbe à la fin."),
              qcm("« Ich ___ gern bewerben. »",
                  ["würde", "werde", "wurde"], 0, "conditionnel."),
              completion("Ich bewerbe mich ___ die Stelle. (um)",
                         ["um"], "um + acc."),
              traduction("Quels sont vos points forts ?",
                         ["Was sind Ihre Stärken?", "Was sind Ihre Stärken"],
                         "Stärken."),
              qcm("« ob » introduit :",
                  ["une question indirecte oui/non", "une cause", "un but"], 0,
                  "ob.")]),
]

MODULE = [module(
    cle=CLE, numero=10, genre="unite",
    titre_de="Arbeitssuche", titre_fr="Recherche d'emploi",
    resume_fr=(
        "Parler de sa candidature, rédiger une lettre de motivation, "
        "comprendre une offre d'emploi et faire un entretien simulé. Grammaire : "
        "würde gern(e), questions indirectes avec ob."
    ),
    objectifs=[
        "Parler de sa candidature et de ses expériences.",
        "Rédiger une lettre de motivation.",
        "Comprendre une offre d'emploi.",
        "Faire un entretien d'embauche (simulé) et poser des questions indirectes.",
    ],
    grammaire=("Konjunktiv II würde gern(e)\nindirekte Fragen mit ob"),
    lecons=LEÇONS, exercices=EXERCICES, couvre="10",
)]

EVALUATION = {
    "cle": f"{CLE}-eval", "module_cle": CLE, "genre": "unite",
    "titre": "Évaluation unité 10 — Arbeitssuche",
    "consigne": "Quatre compétences. HÖREN et LESEN sont corrigés automatiquement ; SCHREIBEN et SPRECHEN reçoivent une correction indicatif.",
    "parties": [
        {"competence": "HOREN", "titre": "HÖREN — écouter et comprendre",
         "questions": [
             dictee("Écoute : « Ich bewerbe mich um die Stelle. »",
                    ["Ich bewerbe mich um die Stelle.", "Ich bewerbe mich um die Stelle"],
                    "candidature."),
             dictee("Écoute : « Was sind Ihre Stärken? »",
                    ["Was sind Ihre Stärken?", "Was sind Ihre Stärken"],
                    "question."),
             qcm("Écoute : que signifie « ob » ?",
                 ["si", "que", "pourquoi"], 0, "ob."),
         ]},
        {"competence": "LESEN", "titre": "LESEN — lire et comprendre",
         "questions": [
             qcm("Texte : « Verkäuferin gesucht, Teilzeit, ab sofort. Anforderungen: Deutsch, Erfahrung. » — Que cherche-t-on ?",
                 ["Une vendeuse", "Un médecin", "Un cuisinier"], 0, "Verkäuferin."),
             qcm("Que signifie « Ich weiß nicht, ob … » ?",
                 ["je ne sais pas si…", "je ne sais pas que…", "je ne sais pas pourquoi"],
                 0, "ob."),
         ]},
        {"competence": "SCHREIBEN", "titre": "SCHREIBEN — écrire",
         "questions": [
             production("Écrivez une lettre de motivation courte.",
                       "Sehr geehrte Frau …, ich bewerbe mich um die Stelle als … . Meine Stärken sind … .",
                       ["ich bewerbe mich um die stelle als", "stärken",
                        "mit freundlichen grüßen"],
                       "Utilisez ob si nécessaire.",
                       "Relisez."),
         ]},
        {"competence": "SPRECHEN", "titre": "SPRECHEN — parler",
         "questions": [
             production("Présentez-vous pour un entretien.",
                       "Ich bin … . Meine Stärken sind … . Ich würde gern … .",
                       ["ich bin", "stärken", "würde gern"],
                       "Utilisez würde gern.",
                       "Enregistrez-vous si possible."),
         ]},
    ],
}
