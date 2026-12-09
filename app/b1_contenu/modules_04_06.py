# -*- coding: utf-8 -*-
"""Programme B1 — modules 4 à 6.

m04 Arbeitswelt      · Konjunktiv II, irreale Bedingungssätze,
                       Pronominaladverbien, Verben mit Präposition
m05 Umweltfreundlich? · Komparativ/Superlativ vor Nomen, damit, um … zu
m06 Blick nach vorn  · Futur I, n-Deklination, Relativsätze im Dativ

Contenu **original** : progression et points de grammaire du manuel, textes,
dialogues et exercices écrits pour la plateforme.
"""
from __future__ import annotations

MODULES = []


# ===========================================================================
# MODULE 4 — Arbeitswelt
# ===========================================================================
MODULES.append({
    "cle": "m04",
    "numero": 4,
    "titre_de": "Arbeitswelt",
    "titre_fr": "Le monde du travail",
    "resume_fr": ("Parler de son métier et de ses souhaits, formuler des "
                  "hypothèses irréelles, exprimer la politesse, utiliser les "
                  "adverbes pronominaux (darauf, womit…), comprendre une offre "
                  "d'emploi et un entretien d'embauche."),
    "chapitre_manuel": "Netzwerk neu B1 — Kap. 4 « Arbeitswelt » (p. 44-53)",
    "grammaire": ("Konjunktiv II · irreale Bedingungssätze · "
                  "Pronominaladverbien · Verben mit Präposition"),
    "lecons": [
        {
            "cle": "m04-l01",
            "ordre": 1,
            "minutes": 32,
            "titre_de": "Der Konjunktiv II",
            "titre_fr": "Le subjonctif II : l'irréel et la politesse",
            "objectifs": [
                "Former le subjonctif II des verbes courants.",
                "Employer würde + infinitif.",
                "Distinguer le réel (Indikativ) de l'irréel (Konjunktiv II).",
                "Utiliser le subjonctif II pour la politesse.",
            ],
            "intro": ("Le subjonctif II sert à parler de ce qui **n'est pas** "
                      "réel : un souhait, une hypothèse, un regret — et à "
                      "adoucir une demande. C'est le mode de « j'aimerais », "
                      "« si j'étais riche », « pourriez-vous ». Il revient "
                      "constamment dans les lettres de motivation et les "
                      "entretiens d'embauche."),
            "explication": [
                {"titre": "1. La formation : radical du prétérit + -e",
                 "texte": ("On part du prétérit, on ajoute un tréma quand "
                           "c'est possible et les terminaisons -e, -est, -e, "
                           "-en, -et, -en : *kam* → ich käme ; *hatte* → ich "
                           "hätte ; *war* → ich wäre ; *wurde* → ich würde. "
                           "Les verbes faibles n'ont pas de tréma : *machte* → "
                           "ich machte (identique au prétérit), d'où le "
                           "recours à **würde**.")},
                {"titre": "2. würde + infinitif",
                 "texte": ("Pour la grande majorité des verbes, on emploie "
                           "**würde** + infinitif : *ich würde kommen* (je "
                           "viendrais), *wir würden arbeiten*. On évite "
                           "« würde + würde » et on préfère les formes "
                           "propres pour les verbes fréquents : *sein*, "
                           "*haben*, les modaux, *wissen*, *geben*.")},
                {"titre": "3. Les formes à connaître par cœur",
                 "texte": ("wäre (serait), hätte (aurait), könnte "
                           "(pourrait), müsste (devrait), sollte (devrait, "
                           "conseil), dürfte (aurait le droit), würde "
                           "(deviendrait), wüsste (saurait), gäbe (donnerait), "
                           "käme (viendrait), ginge (irait), bräuchte "
                           "(aurait besoin).")},
                {"titre": "4. La politesse",
                 "texte": ("Le subjonctif II adoucit : *Könnten Sie mir "
                           "helfen?* (pourriez-vous m'aider ?) au lieu de "
                           "*Können Sie…*, qui est neutre. *Ich hätte eine "
                           "Frage* (j'aurais une question), *Ich würde gern…* "
                           "(j'aimerais bien…), *Wäre es möglich, dass…?*")},
                {"titre": "5. Le souhait et le regret",
                 "texte": ("Souhait réalisable : *Wenn ich nur mehr Zeit "
                           "hätte!* Regret sur le passé : **hätte + "
                           "participe passé** : *Ich hätte früher anfangen "
                           "sollen* (j'aurais dû commencer plus tôt). "
                           "Attention : pour le passé irréel, on emploie "
                           "l'auxiliaire au subjonctif II + infinitif passé "
                           "ou participe.")},
            ],
            "comparaison_fr": ("Le français emploie le conditionnel "
                               "(« je viendrais ») et le subjonctif imparfait "
                               "(« si j'étais »). L'allemand n'a qu'un seul "
                               "outil, le Konjunktiv II, qui couvre les deux — "
                               "d'où le nombre de formes à mémoriser."),
            "erreurs": [
                {"faux": "Ich würde sein glücklich.",
                 "juste": "Ich wäre glücklich.",
                 "pourquoi": ("sein a sa propre forme de subjonctif II : "
                              "wäre. On ne dit jamais *würde sein*.")},
                {"faux": "Ich würde haben Zeit.",
                 "juste": "Ich hätte Zeit.",
                 "pourquoi": ("haben a sa forme propre : hätte.")},
                {"faux": "Wenn ich reich bin, würde ich reisen.",
                 "juste": "Wenn ich reich wäre, würde ich reisen.",
                 "pourquoi": ("L'hypothèse irréelle exige le subjonctif II "
                              "dans les deux propositions.")},
                {"faux": "Ich würde können kommen.",
                 "juste": "Ich könnte kommen.",
                 "pourquoi": ("Les modaux ne se mettent pas à würde + "
                              "infinitif : ils ont leur propre forme.")},
            ],
            "exceptions": [
                "**mögen** → möchte, qui sert de présent poli et non de "
                "subjonctif.",
                "**brauchen** fait souvent bräuchte, forme acceptée à côté de "
                "*würde brauchen*.",
                "Les verbes faibles gardent la même forme qu'au prétérit : "
                "*ich machte* peut donc signifier « je fis » ou « je ferais » "
                "— le contexte tranche.",
            ],
            "vocabulaire": [
                ["der Beruf, -e", "", "le métier", "Was ist Ihr Beruf?",
                 "Quel est votre métier ?"],
                ["die Stelle, -n", "", "le poste", "Ich suche eine neue Stelle.",
                 "Je cherche un nouveau poste."],
                ["sich bewerben um", "bewarb sich, hat sich beworben", "postuler à",
                 "Ich bewerbe mich um die Stelle als Buchhalter.",
                 "Je postule au poste de comptable."],
                ["die Bewerbung, -en", "", "la candidature",
                 "Meine Bewerbung ist fast fertig.", "Ma candidature est presque prête."],
                ["das Vorstellungsgespräch, -e", "", "l'entretien d'embauche",
                 "Das Vorstellungsgespräch war anstrengend.",
                 "L'entretien d'embauche a été éprouvant."],
                ["die Erfahrung, -en", "", "l'expérience",
                 "Ich habe fünf Jahre Erfahrung.", "J'ai cinq ans d'expérience."],
                ["die Ausbildung, -en", "", "la formation professionnelle",
                 "Ich habe eine Ausbildung als Koch gemacht.",
                 "J'ai suivi une formation de cuisinier."],
                ["der Lebenslauf, -ä+e", "", "le CV",
                 "Der Lebenslauf sollte kurz sein.", "Le CV doit être court."],
                ["die Kündigung, -en", "", "la démission, le licenciement",
                 "Ich habe die Kündigung erhalten.", "J'ai reçu la lettre de licenciement."],
                ["kündigen", "kündigte, hat gekündigt", "démissionner, licencier",
                 "Ich kündige zum Ende des Monats.", "Je démissionne à la fin du mois."],
                ["die Gehaltsvorstellung, -en", "", "les prétentions salariales",
                 "Wie sind Ihre Gehaltsvorstellungen?",
                 "Quelles sont vos prétentions salariales ?"],
                ["die Fortbildung, -en", "", "la formation continue",
                 "Die Firma zahlt die Fortbildung.", "L'entreprise paie la formation."],
                ["zuverlässig", "", "fiable", "Sie ist sehr zuverlässig.",
                 "Elle est très fiable."],
                ["die Arbeitszeit, -en", "", "le temps de travail",
                 "Die Arbeitszeit ist flexibel.", "Le temps de travail est flexible."],
                ["der Feierabend", "", "la fin de la journée de travail",
                 "Endlich Feierabend!", "Enfin la fin de journée !"],
            ],
            "familles": [
                {"titre": "sich bewerben — postuler",
                 "liste": [("sich bewerben", "postuler"), ("die Bewerbung", "la candidature"),
                           ("der Bewerber", "le candidat"),
                           ("die Bewerbungsunterlagen", "le dossier de candidature")]},
                {"titre": "die Arbeit — le travail",
                 "liste": [("die Arbeit", "le travail"), ("arbeiten", "travailler"),
                           ("der Arbeitgeber", "l'employeur"), ("der Arbeitnehmer", "le salarié"),
                           ("arbeitslos", "au chômage")]},
            ],
            "synonymes": [
                ("die Stelle", "der Job", "le poste — Job est familier"),
                ("die Bewerbung", "das Bewerbungsschreiben", "la candidature / la lettre"),
                ("die Fortbildung", "die Weiterbildung", "la formation continue — "
                 "Weiterbildung est plus général"),
            ],
            "antonymes": [
                ("die Stelle", "die Arbeitslosigkeit", "le poste / le chômage"),
                ("kündigen", "einstellen", "démissionner / embaucher"),
                ("der Arbeitgeber", "der Arbeitnehmer", "l'employeur / le salarié"),
            ],
            "expressions": [
                ["Ich würde mich sehr freuen.", "Je serais très heureux.", "Formule de lettre de motivation."],
                ["Könnten Sie mir bitte helfen?", "Pourriez-vous m'aider, s'il vous plaît ?", "Politesse, subjonctif II."],
                ["Wenn ich das gewusst hätte!", "Si je l'avais su !", "Regret au passé."],
                ["Ich hätte eine Frage.", "J'aurais une question.", "Introduction polie en réunion."],
                ["Das wäre mein Traumjob.", "Ce serait mon métier de rêve.", "wäre + nom."],
            ],
            "dialogue": {
                "titre": "Ein Vorstellungsgespräch",
                "presentation": ("Miary passe un entretien d'embauche dans une "
                                 "entreprise de logistique. Elle emploie le "
                                 "subjonctif II pour rester polie."),
                "de": [
                    "Frau Weiss: Guten Tag, nehmen Sie bitte Platz. Was reizt Sie an dieser Stelle?",
                    "Miary: Guten Tag. Ich würde gern in einem internationalen Team arbeiten.",
                    "Frau Weiss: Und was könnten Sie bei uns einbringen?",
                    "Miary: Ich habe drei Jahre Erfahrung im Einkauf. Ich wäre flexibel einsetzbar.",
                    "Frau Weiss: Wie sind Ihre Gehaltsvorstellungen?",
                    "Miary: Ich hätte gern 3.200 Euro brutto. Wäre das möglich?",
                    "Frau Weiss: Das könnten wir prüfen. Hätten Sie nächste Woche Zeit für ein zweites Gespräch?",
                    "Miary: Ja, das würde gut passen. Vielen Dank!",
                ],
                "fr": [
                    "Mme Weiss : Bonjour, asseyez-vous, je vous prie. Qu'est-ce qui vous attire dans ce poste ?",
                    "Miary : Bonjour. J'aimerais travailler dans une équipe internationale.",
                    "Mme Weiss : Et qu'est-ce que vous pourriez apporter chez nous ?",
                    "Miary : J'ai trois ans d'expérience dans les achats. Je serais disponible de façon flexible.",
                    "Mme Weiss : Quelles sont vos prétentions salariales ?",
                    "Miary : J'aimerais 3 200 euros brut. Serait-ce possible ?",
                    "Mme Weiss : Nous pourrions l'examiner. Auriez-vous le temps la semaine prochaine pour un second entretien ?",
                    "Miary : Oui, cela conviendrait bien. Merci beaucoup !",
                ],
            },
            "resume": ("Le subjonctif II exprime l'irréel et la politesse. "
                       "Formation : radical du prétérit + tréma + terminaisons "
                       "-e, -est, -e, -en, -et, -en. On emploie würde + "
                       "infinitif sauf pour sein (wäre), haben (hätte), les "
                       "modaux (könnte, müsste…) et quelques verbes fréquents "
                       "(wüsste, gäbe, käme)."),
            "essentiel": [
                "wäre, hätte, könnte, müsste, sollte, dürfte, würde.",
                "würde + infinitif pour tous les autres verbes.",
                "Jamais *würde sein* ni *würde haben*.",
                "Politesse : Könnten Sie…? / Ich hätte eine Frage.",
                "Regret : hätte + participe passé (Ich hätte früher anfangen sollen).",
            ],
        },
        {
            "cle": "m04-l02",
            "ordre": 2,
            "minutes": 30,
            "titre_de": "Irreale Bedingungssätze",
            "titre_fr": "Les phrases conditionnelles irréelles",
            "objectifs": [
                "Former une condition irréelle avec wenn.",
                "Employer la variante sans wenn (inversion).",
                "Distinguer condition réelle et condition irréelle.",
                "Exprimer le regret et le reproche au passé.",
            ],
            "intro": ("« Si j'avais le temps, je viendrais. » Ce type de phrase "
                      "ne décrit pas un fait, mais une hypothèse que l'on sait "
                      "fausse ou improbable. L'allemand y emploie le "
                      "subjonctif II dans **les deux** propositions — c'est ce "
                      "qui le distingue du simple si français."),
            "explication": [
                {"titre": "1. La structure de base",
                 "texte": ("*Wenn ich Zeit hätte, (dann) würde ich kommen.* "
                           "La subordonnée contient le subjonctif II à la fin, "
                           "la principale aussi. **dann** est facultatif et "
                           "n'occupe pas la position 1 (la subordonnée la "
                           "prend déjà).")},
                {"titre": "2. Sans wenn : l'inversion",
                 "texte": ("On peut supprimer **wenn** et commencer par le "
                           "verbe : *Hätte ich Zeit, würde ich kommen.* C'est "
                           "élégant, fréquent à l'écrit. Attention : le verbe "
                           "conjugué passe alors en position 1 et le sujet "
                           "après lui.")},
                {"titre": "3. Réel contre irréel",
                 "texte": ("Réel : *Wenn ich Zeit habe, komme ich* (indicatif "
                           "— c'est possible). Irréel : *Wenn ich Zeit hätte, "
                           "käme ich* (subjonctif II — ce n'est pas le cas). "
                           "En français, le subjonctif imparfait (« si j'avais, "
                           "je viendrais ») marque la même différence.")},
                {"titre": "4. Le passé irréel",
                 "texte": ("Pour un regret sur le passé : **hätte** + "
                           "participe II + auxiliaire à l'infinitif, ou "
                           "**wäre** + participe II : *Wenn ich das gewusst "
                           "hätte, wäre ich gekommen.* (Si je l'avais su, je "
                           "serais venu.)")},
                {"titre": "5. Les formules de reproche",
                 "texte": ("*Das hättest du sagen müssen* (tu aurais dû le "
                           "dire), *Du hättest anrufen sollen* (tu aurais dû "
                           "appeler), *Ich hätte das anders gemacht* (je "
                           "l'aurais fait autrement). Le modal reste à "
                           "l'infinitif en fin de phrase.")},
            ],
            "comparaison_fr": ("Le français : « si + imparfait → conditionnel ». "
                               "L'allemand : **subjonctif II → subjonctif II**. "
                               "Un francophone met souvent spontanément "
                               "l'indicatif dans la subordonnée, ce qui change "
                               "le sens et sonne fautif."),
            "erreurs": [
                {"faux": "Wenn ich Zeit hätte, ich würde kommen.",
                 "juste": "Wenn ich Zeit hätte, würde ich kommen.",
                 "pourquoi": ("La subordonnée occupe la position 1 : la "
                              "principale commence par le verbe (inversion).")},
                {"faux": "Wenn ich reich bin, würde ich ein Haus kaufen.",
                 "juste": "Wenn ich reich wäre, würde ich ein Haus kaufen.",
                 "pourquoi": ("Une hypothèse irréelle demande le subjonctif II "
                              "dans les deux propositions.")},
                {"faux": "Wenn ich das gewusst hätte, ich wäre gekommen.",
                 "juste": "Wenn ich das gewusst hätte, wäre ich gekommen.",
                 "pourquoi": ("L'inversion est obligatoire après la subordonnée.")},
                {"faux": "Ich würde das anders machen haben.",
                 "juste": "Ich hätte das anders gemacht.",
                 "pourquoi": ("Le passé irréel se forme avec hätte + participe "
                              "passé.")},
            ],
            "exceptions": [
                "Avec la subordonnée en tête, **dann** peut suivre le verbe : "
                "*Wenn ich Zeit hätte, dann würde ich kommen.*",
                "Certaines formules figées gardent l'indicatif : *Wenn du "
                "meinst…* (si tu veux), *Wenn es sein muss…*",
                "**sonst** remplace la subordonnée : *Ich beeile mich, sonst "
                "würde ich zu spät kommen.*",
            ],
            "vocabulaire": [
                ["die Bedingung, -en", "", "la condition",
                 "Unter einer Bedingung komme ich.", "Je viens à une condition."],
                ["bedingungslos", "", "sans condition", "Er hilft bedingungslos.",
                 "Il aide sans condition."],
                ["die Voraussetzung, -en", "", "le prérequis",
                 "Gute Deutschkenntnisse sind Voraussetzung.",
                 "De bonnes connaissances de l'allemand sont requises."],
                ["die Möglichkeit, -en", "", "la possibilité",
                 "Es gäbe noch eine Möglichkeit.", "Il y aurait encore une possibilité."],
                ["der Traum, -ä+e", "", "le rêve", "Mein Traum wäre ein eigenes Büro.",
                 "Mon rêve serait un bureau à moi."],
                ["verwirklichen", "verwirklichte, hat verwirklicht", "réaliser (un projet)",
                 "Ich möchte meine Idee verwirklichen.", "Je voudrais réaliser mon idée."],
                ["sonst", "", "sinon", "Beeil dich, sonst kommen wir zu spät.",
                 "Dépêche-toi, sinon nous serons en retard."],
                ["jedoch", "", "toutefois", "Ich würde gern, jedoch habe ich keine Zeit.",
                 "Je voudrais bien, toutefois je n'ai pas le temps."],
                ["leider", "", "malheureusement", "Leider kann ich nicht kommen.",
                 "Malheureusement, je ne peux pas venir."],
                ["hoffentlich", "", "espérons que", "Hoffentlich klappt es.",
                 "Espérons que cela marche."],
                ["falls", "", "au cas où", "Falls es regnet, bleiben wir hier.",
                 "Au cas où il pleuvrait, nous restons ici."],
                ["es sei denn", "", "à moins que", "Ich komme, es sei denn, es schneit.",
                 "Je viens, à moins qu'il neige."],
                ["sich vorstellen", "stellte sich vor, hat sich vorgestellt", "s'imaginer",
                 "Stellen Sie sich vor, Sie hätten mehr Zeit.",
                 "Imaginez que vous ayez plus de temps."],
                ["der Wunsch, -ä+e", "", "le souhait", "Hast du einen besonderen Wunsch?",
                 "As-tu un souhait particulier ?"],
                ["erfüllen", "erfüllte, hat erfüllt", "exaucer, remplir",
                 "Die Firma hat ihren Wunsch erfüllt.",
                 "L'entreprise a exaucé son souhait."],
            ],
            "familles": [
                {"titre": "die Bedingung — la condition",
                 "liste": [("die Bedingung", "la condition"),
                           ("bedingt", "conditionnel, conditionné"),
                           ("bedingungslos", "sans condition"),
                           ("unter der Bedingung, dass", "à condition que")]},
                {"titre": "der Wunsch — le souhait",
                 "liste": [("der Wunsch", "le souhait"), ("wünschen", "souhaiter"),
                           ("wunschlos", "sans désir"),
                           ("Wunschdenken", "pensée magique")]},
            ],
            "synonymes": [
                ("falls", "wenn", "au cas où / si — falls est plus hypothétique"),
                ("sonst", "andernfalls", "sinon — andernfalls est plus formel"),
                ("der Wunsch", "der Traum", "le souhait / le rêve"),
            ],
            "antonymes": [
                ("die Bedingung", "die Voraussetzung", "la condition posée / le prérequis"),
                ("erfüllen", "verweigern", "exaucer / refuser"),
                ("hoffentlich", "leider", "espérons / malheureusement"),
            ],
            "expressions": [
                ["An deiner Stelle würde ich …", "À ta place, je …", "Conseil avec subjonctif II."],
                ["Wenn ich du wäre, …", "Si j'étais toi, …", "Formule familière de conseil."],
                ["Das wäre schön, aber …", "Ce serait beau, mais …", "Réponse à un souhait."],
                ["Es sei denn, …", "À moins que …", "Exception à une condition."],
                ["Sonst hätte ich es nicht geschafft.", "Sinon, je n'y serais pas arrivé.", "Regret inversé."],
            ],
            "dialogue": {
                "titre": "Wenn ich mehr Zeit hätte …",
                "presentation": ("Deux collègues imaginent ce qu'ils feraient "
                                 "avec plus de temps et d'argent."),
                "de": [
                    "Noro: Wenn ich mehr Zeit hätte, würde ich endlich Spanisch lernen.",
                    "Hery: Und wenn du im Lotto gewinnen würdest?",
                    "Noro: Dann würde ich ein Jahr reisen. Und du?",
                    "Hery: An deiner Stelle würde ich nicht kündigen. Ich hätte Angst.",
                    "Noro: Hätte ich genug Geld, würde ich es trotzdem tun.",
                    "Hery: Wenn ich das gewusst hätte, wäre ich früher ins Ausland gegangen.",
                    "Noro: Das hättest du sagen sollen!",
                    "Hery: Ja, aber jetzt ist es zu spät. Sonst hätte ich es gemacht.",
                ],
                "fr": [
                    "Noro : Si j'avais plus de temps, j'apprendrais enfin l'espagnol.",
                    "Hery : Et si tu gagnais au loto ?",
                    "Noro : Alors je voyagerais un an. Et toi ?",
                    "Hery : À ta place, je ne démissionnerais pas. J'aurais peur.",
                    "Noro : Si j'avais assez d'argent, je le ferais quand même.",
                    "Hery : Si je l'avais su, je serais parti à l'étranger plus tôt.",
                    "Noro : Tu aurais dû le dire !",
                    "Hery : Oui, mais maintenant c'est trop tard. Sinon je l'aurais fait.",
                ],
            },
            "resume": ("Une condition irréelle emploie le subjonctif II dans "
                       "les deux propositions : *Wenn ich Zeit hätte, würde "
                       "ich kommen.* On peut supprimer wenn : *Hätte ich Zeit, "
                       "würde ich kommen.* Au passé : hätte/wäre + participe II. "
                       "La subordonnée en tête impose l'inversion."),
            "essentiel": [
                "Subjonctif II → subjonctif II dans les deux propositions.",
                "Inversion possible : Hätte ich Zeit, würde ich kommen.",
                "Passé irréel : Wenn ich das gewusst hätte, wäre ich gekommen.",
                "Reproche : Das hättest du sagen sollen.",
                "sonst remplace souvent la subordonnée.",
            ],
        },
        {
            "cle": "m04-l03",
            "ordre": 3,
            "minutes": 30,
            "titre_de": "Pronominaladverbien",
            "titre_fr": "Les adverbes pronominaux : darauf, womit, daran",
            "objectifs": [
                "Former les adverbes pronominaux avec da(r)- et wo(r)-.",
                "Savoir quand employer da- et quand employer le pronom.",
                "Poser une question sur une chose avec worauf, womit, woran.",
                "Employer les verbes à préposition fixe.",
            ],
            "intro": ("Les verbes allemands sont souvent liés à une "
                      "préposition : *warten auf*, *sich freuen über*, "
                      "*sprechen von*. Quand le complément est une **chose**, "
                      "l'allemand ne dit pas « sur elle » mais fabrique un mot "
                      "unique : **darauf**, **darüber**, **davon**. À "
                      "l'interrogation : **worauf?**, **worüber?**, **wovon?** "
                      "Ces formes sont omniprésentes dans l'allemand courant."),
            "explication": [
                {"titre": "1. da(r)- + préposition",
                 "texte": ("Devant une voyelle, da- prend un **r** : da**r**auf, "
                           "da**r**über, da**r**an, da**r**in, da**r**um. "
                           "Devant une consonne, pas de r : da**mit**, da**von**, "
                           "da**für**, da**bei**, da**nach**. Cela désigne une "
                           "chose déjà mentionnée : *Ich freue mich darauf* "
                           "(je m'en réjouis).")},
                {"titre": "2. wo(r)- pour interroger sur une chose",
                 "texte": ("wo**r**auf wartest du? (qu'attends-tu ?), "
                           "wo**r**über sprichst du? (de quoi parles-tu ?), "
                           "wo**mit** fährst du? (avec quoi voyages-tu ?), "
                           "wo**von** träumst du? (de quoi rêves-tu ?).")},
                {"titre": "3. Quand faut-il un pronom personnel ?",
                 "texte": ("Pour désigner une **personne**, on emploie le "
                           "pronom personnel au cas voulu par la préposition : "
                           "*auf ihn* (pas *darauf*), *über sie* (pas "
                           "*darüber*). À l'interrogation sur une personne : "
                           "*Auf wen wartest du?* — et non *worauf*. La règle "
                           "est mécanique : **chose → da(r)- ; personne → "
                           "pronom**.")},
                {"titre": "4. Les verbes à préposition",
                 "texte": ("Chaque verbe impose sa préposition et son cas : "
                           "*warten **auf** + accusatif*, *sich interessieren "
                           "**für** + accusatif*, *sich beschäftigen **mit** + "
                           "datif*, *gehören **zu** + datif*, *abhängen "
                           "**von** + datif*, *sich bewerben **um** + "
                           "accusatif*. C'est la préposition demandée par le "
                           "verbe, pas une logique de sens.")},
                {"titre": "5. Les corrélatifs en début de phrase",
                 "texte": ("Le complément peut être rejeté en fin de "
                           "proposition et rappelé au début par l'adverbe "
                           "prononcial : *Ich freue mich **darauf**, dass du "
                           "kommst.* *Er hat **damit** angefangen, den Bericht "
                           "zu schreiben.* Le verbe garde sa préposition.")},
            ],
            "comparaison_fr": ("Le français dit « y penser », « en parler », "
                               "« compter dessus » — des pronoms invariables. "
                               "L'allemand recombine **préposition du verbe + "
                               "da** : *daran*, *davon*, *darauf*. La "
                               "préposition n'est jamais supprimée ; elle est "
                               "seulement fusionnée avec da."),
            "erreurs": [
                {"faux": "Ich freue mich über es.",
                 "juste": "Ich freue mich darüber.",
                 "pourquoi": ("Une chose, déjà nommée → adverbe pronominal "
                              "darüber.")},
                {"faux": "Ich warte auf es.",
                 "juste": "Ich warte darauf.",
                 "pourquoi": ("Chose → darauf.")},
                {"faux": "Worauf wartest du? — Ich warte auf meine Schwester.",
                 "juste": "Auf wen wartest du? — Ich warte auf meine Schwester.",
                 "pourquoi": ("Pour une personne, on emploie la préposition + "
                              "pronom interrogatif : auf wen.")},
                {"faux": "Ich interessiere mich daran.",
                 "juste": "Ich interessiere mich dafür.",
                 "pourquoi": ("interessieren, se construit avec **für**, donc "
                              "dafür et non daran.")},
            ],
            "exceptions": [
                "**da-** peut aussi introduire une subordonnée avec dass : "
                "*Ich bin **dafür**, dass wir früher anfangen.*",
                "**daran** signifie aussi « à cela » au sens spatial : *Ich "
                "sitze daran* (je suis assis à côté, en train de m'y mettre).",
                "Certains verbes admettent les deux : *sprechen über* / "
                "*davon sprechen*.",
            ],
            "vocabulaire": [
                ["warten auf", "wartete, hat gewartet", "attendre (+ acc.)",
                 "Ich warte auf den Bus.", "J'attends le bus."],
                ["sich interessieren für", "", "s'intéresser à (+ acc.)",
                 "Ich interessiere mich für Technik.", "Je m'intéresse à la technique."],
                ["sich beschäftigen mit", "", "s'occuper de (+ dat.)",
                 "Ich beschäftige mich mit Buchhaltung.", "Je m'occupe de comptabilité."],
                ["gehören zu", "", "faire partie de (+ dat.)",
                 "Das gehört zu meinem Alltag.", "Cela fait partie de mon quotidien."],
                ["abhängen von", "hing ab, hat abgehangen", "dépendre de",
                 "Das hängt vom Wetter ab.", "Cela dépend du temps."],
                ["sich bewerben um", "", "postuler à", "Ich bewerbe mich um die Stelle.",
                 "Je postule au poste."],
                ["sich erinnern an", "", "se souvenir de", "Ich erinnere mich daran.",
                 "Je m'en souviens."],
                ["sich entscheiden für", "entschied sich, hat sich entschieden", "choisir",
                 "Ich habe mich für den Kurs entschieden.", "J'ai choisi le cours."],
                ["sich gewöhnen an", "", "s'habituer à", "Ich habe mich daran gewöhnt.",
                 "Je m'y suis habitué."],
                ["träumen von", "", "rêver de", "Ich träume von einer Weltreise.",
                 "Je rêve d'un tour du monde."],
                ["zweifeln an", "", "douter de", "Ich zweifle an meinem Plan.",
                 "Je doute de mon plan."],
                ["achten auf", "", "faire attention à", "Achten Sie auf die Frist!",
                 "Faites attention au délai !"],
                ["sich ärgern über", "", "s'énerver de", "Sie ärgert sich darüber.",
                 "Elle s'en énerve."],
                ["davon ausgehen", "", "partir du principe que",
                 "Ich gehe davon aus, dass es klappt.", "Je pars du principe que cela marchera."],
                ["zusammenfassen", "fasste zusammen, hat zusammengefasst", "résumer",
                 "Fassen Sie bitte den Plan zusammen.", "Veuillez résumer le plan."],
            ],
            "familles": [
                {"titre": "sprechen — parler",
                 "liste": [("sprechen", "parler"), ("die Sprache", "la langue"),
                           ("das Gespräch", "la conversation"),
                           ("besprechen", "discuter de")]},
                {"titre": "arbeiten — travailler",
                 "liste": [("arbeiten", "travailler"), ("die Arbeit", "le travail"),
                           ("der Mitarbeiter", "le collaborateur"),
                           ("bearbeiten", "travailler sur, traiter")]},
            ],
            "synonymes": [
                ("sich beschäftigen mit", "sich befassen mit", "s'occuper de — "
                 "befassen est plus formel"),
                ("abhängen von", "liegen an", "dépendre de — liegen an est plus oral"),
                ("sich entscheiden für", "sich entschließen zu", "décider de — "
                 "entschließen est plus solennel"),
            ],
            "antonymes": [
                ("sich interessieren für", "sich langweilen bei", "s'intéresser à / s'ennuyer à"),
                ("zustimmen", "widersprechen", "être d'accord / contredire"),
                ("beginnen mit", "aufhören mit", "commencer / arrêter"),
            ],
            "expressions": [
                ["Worauf kommt es an?", "Sur quoi cela repose-t-il ?", "Tournure très courante en entretien."],
                ["Es kommt darauf an.", "Cela dépend.", "Réponse passe-partout."],
                ["Ich gehe davon aus, dass …", "Je pars du principe que …", "Formule professionnelle."],
                ["Ich freue mich darauf.", "Je m'en réjouis.", "Promesse de réponse."],
                ["Ich habe mich dafür entschieden.", "Je l'ai choisi.", "Décision assumée."],
            ],
            "dialogue": {
                "titre": "Ein Bewerbungscoaching",
                "presentation": ("Sitra se prépare à un entretien avec une "
                                 "conseillère, qui l'aide à employer les "
                                 "adverbes pronominaux."),
                "de": [
                    "Coach: Womit haben Sie sich zuletzt beschäftigt?",
                    "Sitra: Ich habe mich mit Kundenbetreuung beschäftigt.",
                    "Coach: Worauf kommt es in dieser Stelle Ihrer Meinung nach an?",
                    "Sitra: Es kommt darauf an, genau zu arbeiten.",
                    "Coach: Gibt es etwas, wovon Sie träumen?",
                    "Sitra: Ich träume davon, ein eigenes Team zu leiten.",
                    "Coach: Sehr gut. Und wie gehen Sie damit um, wenn es Stress gibt?",
                    "Sitra: Ich versuche, mich nicht darüber zu ärgern, und plane neu.",
                ],
                "fr": [
                    "Coach : De quoi vous êtes-vous occupée en dernier ?",
                    "Sitra : Je me suis occupée du service client.",
                    "Coach : Selon vous, sur quoi repose ce poste ?",
                    "Sitra : Cela repose sur la précision du travail.",
                    "Coach : Y a-t-il quelque chose dont vous rêvez ?",
                    "Sitra : Je rêve de diriger ma propre équipe.",
                    "Coach : Très bien. Et comment gérez-vous le stress ?",
                    "Sitra : J'essaie de ne pas m'en énerver et je replanifie.",
                ],
            },
            "resume": ("Les adverbes pronominaux remplacent une chose "
                       "introduite par une préposition : da(r)- + préposition, "
                       "et wo(r)- à l'interrogation. Devant une personne, on "
                       "emploie le pronom personnel : auf ihn, über sie, auf "
                       "wen. Chaque verbe impose sa préposition, à mémoriser "
                       "avec le verbe."),
            "essentiel": [
                "Chose → darauf, darüber, davon, damit, dafür.",
                "Personne → auf ihn, über sie, mit ihr.",
                "Question sur une chose : worauf? womit? wovon?",
                "Question sur une personne : auf wen? über wen? mit wem?",
                "La préposition reste celle du verbe, jamais une autre.",
            ],
        },
        {
            "cle": "m04-l04",
            "ordre": 4,
            "minutes": 28,
            "titre_de": "Sich erfolgreich bewerben",
            "titre_fr": "Postuler et réussir un entretien",
            "objectifs": [
                "Lire une offre d'emploi et repérer les exigences.",
                "Structurer une lettre de motivation simple.",
                "Répondre aux questions classiques d'un entretien.",
                "Employer les formules de politesse professionnelle.",
            ],
            "intro": ("Cette leçon quitte la grammaire pure pour la "
                      "**compétence écrite et orale** : lire une annonce, "
                      "écrire un courrier de candidature, tenir un entretien. "
                      "C'est le cœur de l'unité « Arbeitswelt » du B1, et "
                      "l'un des sujets les plus fréquents à l'écrit comme à "
                      "l'oral."),
            "explication": [
                {"titre": "1. Lire l'annonce : les mots qui comptent",
                 "texte": ("*Wir suchen…* (nous cherchons), *Voraussetzungen* "
                           "(ce qu'il faut), *Ihre Aufgaben* (vos missions), "
                           "*Wir bieten* (nous offrons), *Vollzeit/Teilzeit* "
                           "(plein/à temps partiel), *ab sofort* (dès "
                           "maintenant), *Bewerbungsfrist* (date limite).")},
                {"titre": "2. La lettre : structure en trois blocs",
                 "texte": ("**Bloc 1** : pourquoi j'écris et où j'ai vu "
                           "l'annonce. **Bloc 2** : ce que j'apporte "
                           "(expérience, formation, qualités) avec un exemple "
                           "concret. **Bloc 3** : disponibilité et demande "
                           "d'entretien. Formules d'ouverture et de clôture : "
                           "*Sehr geehrte Damen und Herren* / *Mit freundlichen "
                           "Grüßen*.")},
                {"titre": "3. Les questions d'entretien",
                 "texte": ("*Erzählen Sie etwas über sich.* *Warum möchten "
                           "Sie bei uns arbeiten?* *Was sind Ihre Stärken und "
                           "Schwächen?* *Wie stellen Sie sich Ihre Zukunft "
                           "vor?* *Haben Sie noch Fragen?* Une réponse de "
                           "B1 : deux ou trois phrases concrètes, pas plus.")},
                {"titre": "4. Les adjectifs qui valorisent",
                 "texte": ("zuverlässig (fiable), flexibel, teamfähig "
                           "(capable de travailler en équipe), belastbar "
                           "(résistant au stress), sorgfältig (soigneux), "
                           "selbstständig (autonome), pünktlich (ponctuel), "
                           "lernbereit (désireux d'apprendre).")},
                {"titre": "5. La stratégie de rédaction",
                 "texte": ("Écrire **d'après un modèle** : recopier la "
                           "structure, remplacer les éléments par les siens, "
                           "puis relire pour vérifier les quatre points : "
                           "salutation, verbe en position 2, prépositions de "
                           "temps justes, signature. C'est la stratégie "
                           "« eigene Texte nach einem Muster schreiben » du "
                           "manuel.")},
            ],
            "comparaison_fr": ("La lettre allemande est **plus sobre et plus "
                               "courte** que la lettre française : pas de "
                               "formules d'introduction lyriques, des phrases "
                               "courtes, un ton factuel. Salutation suivie "
                               "d'une virgule et suite en minuscule, signature "
                               "manuscrite."),
            "erreurs": [
                {"faux": "Sehr geehrte Damen und Herren. Ich bewerbe mich …",
                 "juste": "Sehr geehrte Damen und Herren, ich bewerbe mich …",
                 "pourquoi": ("Les quatre points remplacent la virgule ; la "
                              "suite commence par une minuscule.")},
                {"faux": "Ich schreibe Ihnen, weil ich interessiere mich für die Stelle.",
                 "juste": "Ich schreibe Ihnen, weil ich mich für die Stelle interessiere.",
                 "pourquoi": ("Verbe conjugué à la fin dans une subordonnée "
                              "avec weil.")},
                {"faux": "Ich habe Erfahrung mit drei Jahre.",
                 "juste": "Ich habe drei Jahre Erfahrung.",
                 "pourquoi": ("La durée se place sans préposition, à "
                              "l'accusatif, avant Erfahrung.")},
                {"faux": "Ich bin sehr gut in Excel.",
                 "juste": "Ich beherrsche Excel sehr gut.",
                 "pourquoi": ("« être bon en » se rend par *sich auskennen mit* "
                              "ou *beherrschen* ; *in* est un anglicisme.")},
            ],
            "exceptions": [
                "Quand le nom du destinataire est connu : *Sehr geehrter Herr "
                "Weber,* / *Sehr geehrte Frau Sommer,* — jamais avec le "
                "prénom seul.",
                "**Mit freundlichen Grüßen** est la clôture standard ; *Mit "
                "besten Grüßen* est plus familier, *Hochachtungsvoll* est "
                "vieilli.",
                "Le CV allemand est souvent accompagné d'une photo — usage "
                "encore courant, mais facultatif.",
            ],
            "vocabulaire": [
                ["die Anzeige, -n", "", "l'annonce",
                 "Ich habe Ihre Anzeige gelesen.", "J'ai lu votre annonce."],
                ["die Anforderung, -en", "", "l'exigence",
                 "Die Anforderungen sind hoch.", "Les exigences sont élevées."],
                ["die Aufgabe, -n", "", "la mission, la tâche",
                 "Meine Aufgaben sind vielfältig.", "Mes missions sont variées."],
                ["die Qualifikation, -en", "", "la qualification",
                 "Ihre Qualifikation passt gut.", "Votre qualification correspond bien."],
                ["die Stärke, -n", "", "la force, le point fort",
                 "Meine Stärke ist die Genauigkeit.", "Ma force est la précision."],
                ["die Schwäche, -n", "", "la faiblesse",
                 "Ich habe auch Schwächen.", "J'ai aussi des faiblesses."],
                ["selbstständig", "", "autonome", "Ich arbeite selbstständig.",
                 "Je travaille de façon autonome."],
                ["teamfähig", "", "capable de travailler en équipe",
                 "Sie ist sehr teamfähig.", "Elle sait très bien travailler en équipe."],
                ["belastbar", "", "résistant au stress",
                 "In diesem Job muss man belastbar sein.",
                 "Dans ce poste, il faut résister au stress."],
                ["sorgfältig", "", "soigneux", "Er arbeitet sorgfältig.",
                 "Il travaille avec soin."],
                ["sich auskennen mit", "kannte sich aus, hat sich ausgekannt", "s'y connaître en",
                 "Ich kenne mich mit Buchhaltung aus.", "Je m'y connais en comptabilité."],
                ["einsteigen", "stieg ein, ist eingestiegen", "démarrer (dans un poste)",
                 "Ich kann ab Mai einsteigen.", "Je peux commencer en mai."],
                ["die Frist, -en", "", "le délai", "Die Frist läuft am 30. ab.",
                 "Le délai expire le 30."],
                ["die Unterlagen", "", "les documents",
                 "Bitte senden Sie Ihre Unterlagen.", "Veuillez envoyer vos documents."],
                ["die Rückmeldung, -en", "", "le retour, la réponse",
                 "Ich freue mich auf Ihre Rückmeldung.",
                 "Dans l'attente de votre réponse."],
            ],
            "familles": [
                {"titre": "die Bewerbung — la candidature",
                 "liste": [("die Bewerbung", "la candidature"),
                           ("sich bewerben", "postuler"),
                           ("das Bewerbungsgespräch", "l'entretien"),
                           ("die Bewerbungsfrist", "le délai de candidature")]},
                {"titre": "die Stärke — la force",
                 "liste": [("die Stärke", "la force"), ("stark", "fort"),
                           ("stärken", "renforcer"), ("verstärken", "renforcer davantage")]},
            ],
            "synonymes": [
                ("die Stelle", "die Position", "le poste — Position est plus formel"),
                ("die Anforderung", "die Erwartung", "l'exigence / l'attente"),
                ("die Rückmeldung", "die Antwort", "le retour / la réponse"),
            ],
            "antonymes": [
                ("die Stärke", "die Schwäche", "la force / la faiblesse"),
                ("selbstständig", "unselbstständig", "autonome / dépendant"),
                ("annehmen", "ablehnen", "accepter / refuser"),
            ],
            "expressions": [
                ["Mit freundlichen Grüßen", "Cordialement", "Clôture standard d'un courrier."],
                ["Hiermit bewerbe ich mich um …", "Je postule par la présente à …", "Ouverture formelle."],
                ["Ich bringe … mit.", "J'apporte …", "Phrase clé du deuxième bloc."],
                ["Über eine Einladung würde ich mich freuen.", "Je serais heureux d'être convoqué.", "Formule de clôture."],
                ["Haben Sie noch Fragen?", "Avez-vous encore des questions ?", "Fin d'entretien."],
            ],
            "dialogue": {
                "titre": "Eine Bewerbung per E-Mail",
                "presentation": ("Fara rédige un courriel de candidature et le "
                                 "relit avec son amie Lena, qui corrige le "
                                 "registre."),
                "de": [
                    "Fara: „Sehr geehrte Frau Sommer, ich habe Ihre Anzeige gelesen und bewerbe mich um die Stelle als Buchhalterin.“",
                    "Lena: Gut. Jetzt sag, warum gerade diese Firma.",
                    "Fara: „Ich arbeite seit drei Jahren in der Buchhaltung und kenne mich mit DATEV aus.“",
                    "Lena: Sehr gut, das ist konkret. Und deine Verfügbarkeit?",
                    "Fara: „Ich könnte ab dem ersten Mai anfangen.“",
                    "Lena: Perfekt. Schlussformel?",
                    "Fara: „Über eine Einladung zu einem Gespräch würde ich mich sehr freuen. Mit freundlichen Grüßen, Fara Rakoto.“",
                    "Lena: Das ist kurz, höflich und klar. Abschicken!",
                ],
                "fr": [
                    "Fara : « Madame Sommer, j'ai lu votre annonce et je postule au poste de comptable. »",
                    "Lena : Bien. Maintenant, dis pourquoi précisément cette entreprise.",
                    "Fara : « Je travaille depuis trois ans en comptabilité et je maîtrise DATEV. »",
                    "Lena : Très bien, c'est concret. Et ta disponibilité ?",
                    "Fara : « Je pourrais commencer le premier mai. »",
                    "Lena : Parfait. La formule de clôture ?",
                    "Fara : « Je serais très heureuse d'être convoquée à un entretien. Cordialement, Fara Rakoto. »",
                    "Lena : C'est court, poli et clair. Envoie !",
                ],
            },
            "resume": ("Une candidature se lit en trois blocs : qui je suis et "
                       "pourquoi j'écris, ce que j'apporte, ce que je propose "
                       "ensuite. Formules : Sehr geehrte Damen und Herren, … / "
                       "Mit freundlichen Grüßen. À l'oral, réponses courtes, "
                       "concrètes, avec un exemple."),
            "essentiel": [
                "Trois blocs : motivation, apport, disponibilité.",
                "Sehr geehrte Damen und Herren, (virgule, minuscule ensuite).",
                "Mit freundlichen Grüßen en clôture.",
                "Adjectifs utiles : zuverlässig, flexibel, teamfähig, belastbar.",
                "Réponses d'entretien : deux ou trois phrases, un exemple.",
            ],
        },
    ],
})


# ===========================================================================
# MODULE 5 — Umweltfreundlich?
# ===========================================================================
MODULES.append({
    "cle": "m05",
    "numero": 5,
    "titre_de": "Umweltfreundlich?",
    "titre_fr": "Écologique ?",
    "resume_fr": ("Parler d'environnement et de consommation, comparer des "
                  "produits, exprimer un but avec damit et um … zu, proposer "
                  "et négocier des solutions dans un groupe."),
    "chapitre_manuel": "Netzwerk neu B1 — Kap. 5 « Umweltfreundlich? » (p. 54-63)",
    "grammaire": ("Komparativ und Superlativ vor Nomen · damit · um … zu"),
    "lecons": [
        {
            "cle": "m05-l01",
            "ordre": 1,
            "minutes": 30,
            "titre_de": "Vergleichen und bewerten",
            "titre_fr": "Comparer et évaluer avec Komparativ et Superlativ",
            "objectifs": [
                "Former le comparatif et le superlatif des adjectifs.",
                "Employer la forme fléchie devant un nom.",
                "Comparer deux produits ou deux habitudes.",
                "Nuancer : viel, wenig, gern, gut.",
            ],
            "intro": ("Comparer est une nécessité quotidienne ; c'est aussi une "
                      "épreuve d'examen fréquente. L'allemand connaît trois "
                      "degrés, comme le français, mais la forme **devant un "
                      "nom** se décline — c'est le point que les "
                      "francophones oublient le plus souvent."),
            "explication": [
                {"titre": "1. Les trois degrés",
                 "texte": ("Positif : *schnell*. Comparatif : *schneller* "
                           "(+ -er). Superlatif : *am schnellsten* (am + -sten). "
                           "Deuxième comparatif possible avec **als** : "
                           "*schneller **als** der Bus*.")},
                {"titre": "2. Les formes irrégulières",
                 "texte": ("gut → besser → am besten ; viel → mehr → am "
                           "meisten ; gern → lieber → am liebsten ; hoch → "
                           "höher → am höchsten ; nah → näher → am nächsten ; "
                           "teuer → teurer (le e tombe).")},
                {"titre": "3. Devant un nom : la déclinaison",
                 "texte": ("Le comparatif et le superlatif se déclinent quand "
                           "ils précèdent un nom : *ein **schnelleres** Auto* "
                           "(une voiture plus rapide), *das **schnellste** "
                           "Auto*, *der **umweltfreundlichste** Verkehr*. La "
                           "terminaison dépend du genre, du cas et de la "
                           "présence d'un déterminant.")},
                {"titre": "4. Comparer deux choses : so … wie / als",
                 "texte": ("Égalité : *so schnell **wie** der Zug*. "
                           "Différence : *schneller **als** der Zug*. Ne "
                           "jamais *wie* après un comparatif — erreur "
                           "classique.")},
                {"titre": "5. Exprimer une progression",
                 "texte": ("*immer + comparatif* : *Es wird **immer** "
                           "schwieriger* (cela devient de plus en plus "
                           "difficile). *viel / etwas / kaum + comparatif* : "
                           "*viel besser*, *etwas teurer*, *kaum schneller*.")},
            ],
            "comparaison_fr": ("Le français a « meilleur » et « mieux », "
                               "l'allemand distingue *besser* (comparatif) et "
                               "*am besten* (superlatif) sans différence de "
                               "nature. La vraie difficulté est la "
                               "**déclinaison** de la forme superlative devant "
                               "le nom, qu'aucune forme française ne prépare."),
            "erreurs": [
                {"faux": "Das Auto ist schneller wie der Bus.",
                 "juste": "Das Auto ist schneller als der Bus.",
                 "pourquoi": ("Après un comparatif : **als**, jamais wie.")},
                {"faux": "Das ist das gute Auto.",
                 "juste": "Das ist das beste Auto.",
                 "pourquoi": ("« Le meilleur » = bester, pas guter.")},
                {"faux": "Ich fahre gern Fahrrad, aber ich fahre mehr gern Zug.",
                 "juste": "Ich fahre gern Fahrrad, aber ich fahre lieber Zug.",
                 "pourquoi": ("Le comparatif de gern est **lieber**.")},
                {"faux": "Das ist ein umweltfreundlicher Auto.",
                 "juste": "Das ist ein umweltfreundlicheres Auto.",
                 "pourquoi": ("Comparatif devant un nom neutre avec ein : "
                              "-es.")},
            ],
            "exceptions": [
                "**teuer** perd son e : teurer, am teuersten.",
                "**dunkel** et **sauer** peuvent aussi perdre leur e : dunkler, "
                "saurer.",
                "**hoch** perd le c devant une terminaison : ein höheres Niveau.",
                "On n'emploie pas le superlatif avec *am* devant un nom : *am "
                "besten* est adverbial seulement.",
            ],
            "vocabulaire": [
                ["umweltfreundlich", "", "respectueux de l'environnement",
                 "Das ist das umweltfreundlichste Produkt.", "C'est le produit le plus écologique."],
                ["der Verkehr", "", "la circulation", "Der Verkehr ist hier stärker.",
                 "La circulation est plus dense ici."],
                ["die Verpackung, -en", "", "l'emballage",
                 "Weniger Verpackung ist besser.", "Moins d'emballage, c'est mieux."],
                ["der Müll", "", "les déchets", "Der Müll wird getrennt.",
                 "Les déchets sont triés."],
                ["die Energie, -n", "", "l'énergie", "Wir sparen Energie.",
                 "Nous économisons l'énergie."],
                ["sparsam", "", "économe", "Das Gerät ist sehr sparsam.",
                 "L'appareil est très économe."],
                ["verbrauchen", "verbrauchte, hat verbraucht", "consommer",
                 "Das Haus verbraucht weniger Strom.", "La maison consomme moins d'électricité."],
                ["der Strom", "", "le courant, l'électricité",
                 "Der Strom kommt aus Wasserkraft.", "L'électricité vient de l'hydroélectricité."],
                ["die Umwelt", "", "l'environnement", "Wir müssen die Umwelt schützen.",
                 "Nous devons protéger l'environnement."],
                ["schützen", "schützte, hat geschützt", "protéger",
                 "Diese Maßnahme schützt die Wälder.", "Cette mesure protège les forêts."],
                ["nachhaltig", "", "durable", "Nachhaltige Produkte sind teurer.",
                 "Les produits durables coûtent plus cher."],
                ["biologisch", "", "biologique", "Wir kaufen biologische Lebensmittel.",
                 "Nous achetons des aliments biologiques."],
                ["das Fahrrad, -ä+e", "", "le vélo", "Das Fahrrad ist das schnellste Verkehrsmittel hier.",
                 "Le vélo est le moyen de transport le plus rapide ici."],
                ["der öffentliche Verkehr", "", "les transports publics",
                 "Ich nutze den öffentlichen Verkehr.", "J'utilise les transports publics."],
                ["vergleichen", "verglich, hat verglichen", "comparer",
                 "Wir vergleichen die Preise.", "Nous comparons les prix."],
            ],
            "familles": [
                {"titre": "umwelt — environnement",
                 "liste": [("die Umwelt", "l'environnement"),
                           ("umweltfreundlich", "écologique"),
                           ("umweltschädlich", "polluant"),
                           ("der Umweltschutz", "la protection de l'environnement")]},
                {"titre": "verbrauchen — consommer",
                 "liste": [("verbrauchen", "consommer"), ("der Verbrauch", "la consommation"),
                           ("der Verbraucher", "le consommateur"),
                           ("sparsam", "économe")]},
            ],
            "synonymes": [
                ("umweltfreundlich", "ökologisch", "écologique"),
                ("sparsam", "effizient", "économe / efficace"),
                ("der Müll", "der Abfall", "les déchets — Abfall est plus formel"),
            ],
            "antonymes": [
                ("umweltfreundlich", "umweltschädlich", "écologique / polluant"),
                ("sparsam", "verschwenderisch", "économe / gaspilleur"),
                ("nachhaltig", "kurzfristig", "durable / à court terme"),
            ],
            "expressions": [
                ["Das ist mir egal.", "Cela m'est égal.", "Pour refuser de comparer."],
                ["Ich ziehe … vor.", "Je préfère …", "vorziehen + accusatif."],
                ["Es könnte schlimmer sein.", "Cela pourrait être pire.", "Formule de résignation."],
                ["Je … desto …", "Plus … plus …", "Aperçu de la leçon 12."],
                ["Im Vergleich zu …", "En comparaison de …", "Formule écrite."],
            ],
            "dialogue": {
                "titre": "Zwei Angebote",
                "presentation": ("Tianà et son frère comparent deux "
                                 "réfrigérateurs en magasin."),
                "de": [
                    "Tianà: Dieser Kühlschrank ist billiger.",
                    "Toky: Ja, aber der andere ist sparsamer. Er verbraucht weniger Strom.",
                    "Tianà: Er ist aber auch größer. Wir haben keine große Küche.",
                    "Toky: Stimmt. Welcher ist der umweltfreundlichste?",
                    "Tianà: Der kleine hier hat die beste Energieklasse.",
                    "Toky: Dann nehmen wir den. Lieber etwas mehr zahlen als später mehr Strom verbrauchen.",
                    "Tianà: Einverstanden. Er ist zwar teurer, aber insgesamt besser.",
                    "Toky: Perfekt. Und die Verpackung lassen wir im Laden.",
                ],
                "fr": [
                    "Tianà : Ce réfrigérateur est moins cher.",
                    "Toky : Oui, mais l'autre est plus économe. Il consomme moins d'électricité.",
                    "Tianà : Mais il est aussi plus grand. Nous n'avons pas une grande cuisine.",
                    "Toky : C'est vrai. Lequel est le plus écologique ?",
                    "Tianà : Le petit ici a la meilleure classe énergétique.",
                    "Toky : Alors prenons celui-là. Mieux vaut payer un peu plus que consommer plus d'électricité ensuite.",
                    "Tianà : D'accord. Il est certes plus cher, mais globalement meilleur.",
                    "Toky : Parfait. Et on laisse l'emballage au magasin.",
                ],
            },
            "resume": ("Comparatif : + -er, superlatif : am + -sten. Devant un "
                       "nom, ces formes se déclinent. Comparaison : so … wie "
                       "(égalité), -er als (différence). Irréguliers : gut / "
                       "besser / am besten, viel / mehr / am meisten, gern / "
                       "lieber / am liebsten."),
            "essentiel": [
                "schneller als — jamais *wie* après un comparatif.",
                "das beste Auto — forme déclinée devant le nom.",
                "lieber / am liebsten pour gern.",
                "immer + comparatif = de plus en plus.",
                "im Vergleich zu + datif pour comparer formellement.",
            ],
        },
        {
            "cle": "m05-l02",
            "ordre": 2,
            "minutes": 30,
            "titre_de": "damit und um … zu",
            "titre_fr": "Exprimer le but : damit et um … zu",
            "objectifs": [
                "Distinguer damit et um … zu.",
                "Placer correctement zu + infinitif.",
                "Reconnaître les cas où damit est obligatoire.",
                "Exprimer un but négatif ou un évitement.",
            ],
            "intro": ("« Pour que » et « afin de » se rendent de deux façons, "
                      "et le choix n'est pas stylistique : il dépend de "
                      "**l'identité des sujets**. Un seul sujet → um … zu ; "
                      "deux sujets différents → damit. C'est un point "
                      "d'examen classique."),
            "explication": [
                {"titre": "1. um … zu : un seul sujet",
                 "texte": ("*Ich lerne Deutsch, **um** in Deutschland **zu** "
                           "arbeiten.* Le sujet de la principale et celui de "
                           "l'infinitif sont les mêmes : ich. On emploie um + "
                           "… + zu + infinitif, le bloc zu à la fin.")},
                {"titre": "2. damit : deux sujets différents",
                 "texte": ("*Ich spreche langsam, **damit** du mich "
                           "verstehst.* Deux sujets : ich et du. On emploie une "
                           "subordonnée avec damit et le verbe conjugué à la "
                           "fin.")},
                {"titre": "3. Pourquoi pas zu seul ?",
                 "texte": ("**um** est obligatoire avec zu dans une "
                           "proposition de but : on ne dit pas *Ich lerne "
                           "Deutsch zu arbeiten*, mais *… um … zu arbeiten*. "
                           "L'oubli de um est l'erreur la plus fréquente.")},
                {"titre": "4. Le but négatif",
                 "texte": ("*Ich nehme den Zug, **um** nicht im Stau **zu** "
                           "stehen.* La négation **nicht** se place juste avant "
                           "zu + infinitif. Avec damit : *Ich beeile mich, "
                           "damit wir nicht zu spät kommen.*")},
                {"titre": "5. Les variantes",
                 "texte": ("**zum** + infinitif substantivé : *zum Lesen* "
                           "(pour lire), *zum Mitnehmen* (à emporter). "
                           "**zwecks** + génitif, très formel. **für** + nom : "
                           "*für die Prüfung* (pour l'examen).")},
            ],
            "comparaison_fr": ("Le français n'a pas cette contrainte : « pour "
                               "que » et « afin de » se choisissent selon le "
                               "registre, pas selon le sujet. En allemand, "
                               "c'est **l'identité du sujet** qui décide, et "
                               "une erreur change la correction."),
            "erreurs": [
                {"faux": "Ich lerne Deutsch zu arbeiten.",
                 "juste": "Ich lerne Deutsch, um zu arbeiten.",
                 "pourquoi": ("um est obligatoire dans la proposition de but.")},
                {"faux": "Ich lerne Deutsch, damit ich in Deutschland arbeiten kann.",
                 "juste": "Ich lerne Deutsch, um in Deutschland zu arbeiten.",
                 "pourquoi": ("Formellement correct mais lourd ; même sujet → "
                              "um … zu. On ajoute kann seulement si l'on veut "
                              "insister sur la capacité.")},
                {"faux": "Ich spreche langsam, um du mich zu verstehen.",
                 "juste": "Ich spreche langsam, damit du mich verstehst.",
                 "pourquoi": ("Deux sujets différents : damit obligatoire.")},
                {"faux": "Um nicht zu spät kommen.",
                 "juste": "Um nicht zu spät zu kommen.",
                 "pourquoi": ("zu précède l'infinitif, toujours.")},
            ],
            "exceptions": [
                "Quand le verbe de la subordonnée avec damit est un modal, "
                "celui-ci va à la fin : *damit du mitkommen kannst*.",
                "**um … zu** peut être antéposé : *Um das zu verstehen, muss "
                "man Deutsch lernen.*",
                "Avec des verbes comme *helfen*, *auffordern*, on peut aussi "
                "employer zu + infinitif sans um : *Ich helfe dir, das zu "
                "verstehen.*",
            ],
            "vocabulaire": [
                ["der Zweck, -e", "", "le but", "Der Zweck heiligt die Mittel.",
                 "La fin justifie les moyens."],
                ["das Ziel, -e", "", "l'objectif", "Mein Ziel ist ein Praktikum.",
                 "Mon objectif est un stage."],
                ["erreichen", "erreichte, hat erreicht", "atteindre",
                 "So erreichen wir das Ziel schneller.", "Ainsi nous atteignons l'objectif plus vite."],
                ["vermeiden", "vermied, hat vermieden", "éviter",
                 "Wir vermeiden Plastik.", "Nous évitons le plastique."],
                ["verhindern", "verhinderte, hat verhindert", "empêcher",
                 "Das verhindert weitere Schäden.", "Cela empêche d'autres dégâts."],
                ["ermöglichen", "ermöglichte, hat ermöglicht", "permettre",
                 "Das Programm ermöglicht ein Praktikum.", "Le programme permet un stage."],
                ["die Maßnahme, -n", "", "la mesure",
                 "Die Maßnahmen greifen langsam.", "Les mesures prennent effet lentement."],
                ["sparen", "sparte, hat gespart", "économiser",
                 "Wir sparen Wasser.", "Nous économisons l'eau."],
                ["verzichten auf", "", "renoncer à",
                 "Ich verzichte auf Plastiktüten.", "Je renonce aux sacs en plastique."],
                ["verwenden", "verwendete, hat verwendet", "utiliser",
                 "Wir verwenden recyceltes Papier.", "Nous utilisons du papier recyclé."],
                ["recyceln", "recycelte, hat recycelt", "recycler",
                 "Glas kann man gut recyceln.", "Le verre se recycle bien."],
                ["die Mülltrennung", "", "le tri des déchets",
                 "Die Mülltrennung ist hier streng.", "Le tri des déchets est strict ici."],
                ["nachfüllen", "füllte nach, hat nachgefüllt", "remplir (à nouveau)",
                 "Man kann die Flasche nachfüllen.", "On peut remplir la bouteille."],
                ["die Alternative, -n", "", "l'alternative",
                 "Gibt es eine Alternative?", "Y a-t-il une alternative ?"],
                ["sich engagieren", "", "s'engager",
                 "Sie engagiert sich für den Klimaschutz.", "Elle s'engage pour la protection du climat."],
            ],
            "familles": [
                {"titre": "sparen — économiser",
                 "liste": [("sparen", "économiser"), ("die Ersparnis", "l'économie réalisée"),
                           ("sparsam", "économe"), ("der Sparer", "l'épargnant")]},
                {"titre": "vermeiden — éviter",
                 "liste": [("vermeiden", "éviter"), ("vermeidbar", "évitable"),
                           ("die Vermeidung", "l'évitement"),
                           ("verhindern", "empêcher")]},
            ],
            "synonymes": [
                ("der Zweck", "das Ziel", "le but / l'objectif"),
                ("vermeiden", "verhindern", "éviter / empêcher"),
                ("verwenden", "benutzen", "utiliser — benutzen est plus concret"),
            ],
            "antonymes": [
                ("sparen", "verschwenden", "économiser / gaspiller"),
                ("vermeiden", "suchen", "éviter / chercher"),
                ("erreichen", "verfehlen", "atteindre / manquer"),
            ],
            "expressions": [
                ["Um es kurz zu machen, …", "Pour faire court, …", "um … zu en incise."],
                ["Das dient dazu, … zu …", "Cela sert à …", "dazu dienen + zu."],
                ["Zu diesem Zweck …", "Dans ce but …", "Formule écrite."],
                ["Es lohnt sich, …", "Cela vaut la peine de …", "Souvent suivi de zu + inf."],
                ["Statt … lieber …", "Plutôt que … plutôt …", "Alternative."],
            ],
            "dialogue": {
                "titre": "Ein Projekt in der Nachbarschaft",
                "presentation": ("Deux habitants discutent d'un projet de "
                                 "compost collectif, en expliquant leurs buts."),
                "de": [
                    "Rado: Wir wollen einen Kompost für das ganze Haus, um weniger Müll zu produzieren.",
                    "Hanta: Gute Idee. Und wer kümmert sich darum?",
                    "Rado: Ich würde eine kleine Gruppe bilden, damit jeder einmal dran ist.",
                    "Hanta: Wir brauchen aber eine Genehmigung, um das im Hof zu machen.",
                    "Rado: Stimmt. Ich spreche mit der Verwaltung, damit es keine Probleme gibt.",
                    "Hanta: Ich kann eine Infoveranstaltung organisieren, um alle Nachbarn zu informieren.",
                    "Rado: Perfekt. Treffen wir uns morgen, um die Aufgaben zu verteilen?",
                    "Hanta: Ja. Damit wir schneller sind, schreibe ich vorher eine Liste.",
                ],
                "fr": [
                    "Rado : Nous voulons un compost pour tout l'immeuble, afin de produire moins de déchets.",
                    "Hanta : Bonne idée. Et qui s'en occupe ?",
                    "Rado : Je formerais un petit groupe, pour que chacun soit de corvée à son tour.",
                    "Hanta : Il nous faut une autorisation pour le faire dans la cour.",
                    "Rado : C'est vrai. Je parle avec la gestion, pour qu'il n'y ait pas de problèmes.",
                    "Hanta : Je peux organiser une réunion d'information pour informer tous les voisins.",
                    "Rado : Parfait. On se voit demain pour répartir les tâches ?",
                    "Hanta : Oui. Pour aller plus vite, j'écris une liste avant.",
                ],
            },
            "resume": ("Un seul sujet → um + … + zu + infinitif. Deux sujets "
                       "différents → subordonnée avec damit (verbe à la fin). "
                       "um est obligatoire. nicht se place juste avant zu + "
                       "infinitif. Deux sujets avec un modal : damit … kannst / "
                       "können."),
            "essentiel": [
                "Même sujet → um … zu.",
                "Sujets différents → damit.",
                "Jamais zu + infinitif seul pour exprimer un but.",
                "nicht avant zu + infinitif.",
                "zum + infinitif substantivé : zum Mitnehmen.",
            ],
        },
        {
            "cle": "m05-l03",
            "ordre": 3,
            "minutes": 28,
            "titre_de": "Über Umweltschutz diskutieren",
            "titre_fr": "Discuter d'environnement et de consommation",
            "objectifs": [
                "Présenter un problème environnemental en trois phrases.",
                "Exprimer son accord, son désaccord, une concession.",
                "Proposer une solution et la justifier.",
                "Comprendre un court texte d'opinion.",
            ],
            "intro": ("L'environnement est un thème transversal : il revient à "
                      "l'oral du B1 sous forme de débat. Cette leçon "
                      "n'enseigne pas de grammaire nouvelle ; elle entraîne la "
                      "**prise de parole argumentée** et le lexique indispensable."),
            "explication": [
                {"titre": "1. Structurer un avis",
                 "texte": ("Meiner Meinung nach … (selon moi) ; Ich finde, dass "
                           "… ; Einerseits … andererseits … (d'un côté … de "
                           "l'autre) ; Das stimmt, aber … (c'est vrai, mais) ; "
                           "Zum Beispiel … (par exemple).")},
                {"titre": "2. Lexique du débat",
                 "texte": ("der Umweltschutz (protection de l'environnement), "
                           "der Klimawandel (changement climatique), die "
                           "Verschmutzung (pollution), der Abfall (déchet), "
                           "die Ressource (ressource), die Mülltrennung.")},
                {"titre": "3. Exprimer la concession",
                 "texte": ("*Zwar …, aber …* (certes …, mais …) : *Zwar ist "
                           "das Auto bequem, aber es ist teuer.* *Einerseits … "
                           "andererseits …* *Trotzdem* (malgré cela) : *Es "
                           "regnet. Trotzdem gehen wir.*")},
                {"titre": "4. Proposer et justifier",
                 "texte": ("*Wir könnten …* (nous pourrions) ; *Ich schlage "
                           "vor, dass …* (je propose que) ; *Das hätte den "
                           "Vorteil, dass …* (cela aurait l'avantage que) ; "
                           "*Was hältst du davon?* (qu'en penses-tu ?).")},
                {"titre": "5. Lire un texte d'opinion",
                 "texte": ("Repérer : la thèse (ce que l'auteur défend), les "
                           "arguments (pourquoi), les exemples (chiffres, "
                           "situations), la conclusion. Au B1, on demande "
                           "souvent de **résumer la position** de l'auteur en "
                           "deux phrases.")},
            ],
            "comparaison_fr": ("Le débat allemand valorise la concision et la "
                               "structure explicite : on annonce son avis, on "
                               "donne un argument, un exemple, puis on cède la "
                               "parole. Le débat français privilégie souvent "
                               "la nuance rhétorique. À l'examen, c'est la "
                               "structure claire qui compte."),
            "erreurs": [
                {"faux": "Meiner Meinung ist das falsch.",
                 "juste": "Meiner Meinung nach ist das falsch.",
                 "pourquoi": ("La formule figée est *meiner Meinung nach*.")},
                {"faux": "Ich bin einverstanden mit das.",
                 "juste": "Ich bin damit einverstanden.",
                 "pourquoi": ("Avec une chose : adverbe pronominal damit.")},
                {"faux": "Einerseits ist es gut, aber andererseits …",
                 "juste": "Einerseits ist es gut, andererseits …",
                 "pourquoi": ("Einerseits et andererseits s'opposent sans "
                              "aber.")},
                {"faux": "Ich denke dass das ist richtig.",
                 "juste": "Ich denke, dass das richtig ist.",
                 "pourquoi": ("Verbe de la subordonnée à la fin.")},
            ],
            "exceptions": [
                "**zwar … aber** peut aussi encadrer deux propositions "
                "complètes : *Zwar ist es teuer, aber es hält lange.*",
                "**Ich finde es gut, dass …** mais aussi **Ich finde es gut, "
                "… zu …** quand les sujets sont identiques.",
                "Certains verbes de position exigent un cas : *Ich halte das "
                "für falsch* (je considère cela faux).",
            ],
            "vocabulaire": [
                ["die Meinung, -en", "", "l'opinion", "Meiner Meinung nach ist das wichtig.",
                 "Selon moi, c'est important."],
                ["der Vorteil, -e", "", "l'avantage", "Der Vorteil ist der Preis.",
                 "L'avantage, c'est le prix."],
                ["der Nachteil, -e", "", "l'inconvénient", "Der Nachteil ist die Zeit.",
                 "L'inconvénient, c'est le temps."],
                ["die Lösung, -en", "", "la solution", "Wir brauchen eine Lösung.",
                 "Nous avons besoin d'une solution."],
                ["das Problem, -e", "", "le problème", "Das Problem ist der Verkehr.",
                 "Le problème, c'est la circulation."],
                ["die Verschmutzung", "", "la pollution", "Die Verschmutzung nimmt zu.",
                 "La pollution augmente."],
                ["der Klimawandel", "", "le changement climatique",
                 "Der Klimawandel betrifft alle.", "Le changement climatique concerne tous."],
                ["die Ressource, -n", "", "la ressource", "Wasser ist eine knappe Ressource.",
                 "L'eau est une ressource rare."],
                ["zunehmen", "nahm zu, hat zugenommen", "augmenter",
                 "Der Müll nimmt zu.", "Les déchets augmentent."],
                ["abnehmen", "nahm ab, hat abgenommen", "diminuer",
                 "Die Emissionen nehmen ab.", "Les émissions diminuent."],
                ["beitragen zu", "trug bei, hat beigetragen", "contribuer à",
                 "Jeder kann dazu beitragen.", "Chacun peut y contribuer."],
                ["der Verzicht", "", "la renonciation", "Der Verzicht ist nicht einfach.",
                 "La renonciation n'est pas facile."],
                ["bewusst", "", "conscient", "Wir leben bewusster als früher.",
                 "Nous vivons plus consciemment qu'avant."],
                ["der Zusammenhang, -ä+e", "", "le lien, le contexte",
                 "Es gibt einen Zusammenhang zwischen beiden.", "Il y a un lien entre les deux."],
                ["die Verantwortung", "", "la responsabilité",
                 "Wir tragen Verantwortung.", "Nous portons une responsabilité."],
            ],
            "familles": [
                {"titre": "die Meinung — l'opinion",
                 "liste": [("die Meinung", "l'opinion"), ("meinen", "penser, estimer"),
                           ("meinerseits", "pour ma part"),
                           ("die öffentliche Meinung", "l'opinion publique")]},
                {"titre": "nehmen — prendre",
                 "liste": [("nehmen", "prendre"), ("zunehmen", "augmenter"),
                           ("abnehmen", "diminuer"), ("teilnehmen", "participer")]},
            ],
            "synonymes": [
                ("die Meinung", "die Ansicht", "l'opinion / le point de vue"),
                ("der Vorteil", "der Nutzen", "l'avantage / l'utilité"),
                ("zunehmen", "steigen", "augmenter"),
            ],
            "antonymes": [
                ("der Vorteil", "der Nachteil", "avantage / inconvénient"),
                ("zunehmen", "abnehmen", "augmenter / diminuer"),
                ("einverstanden", "dagegen", "d'accord / contre"),
            ],
            "expressions": [
                ["Meiner Meinung nach …", "Selon moi …", "Formule d'ouverture d'avis."],
                ["Da bin ich anderer Meinung.", "Là, je ne suis pas d'accord.", "Désaccord poli."],
                ["Das leuchtet mir ein.", "Je comprends, c'est convaincant.", "Accord argumenté."],
                ["Was hältst du davon?", "Qu'en penses-tu ?", "Demande d'avis."],
                ["Auf der einen Seite …, auf der anderen Seite …", "D'un côté …, de l'autre …", "Balancement écrit."],
            ],
            "dialogue": {
                "titre": "Plastikfrei einkaufen?",
                "presentation": ("Deux amis débattent des courses sans "
                                 "emballage, avec arguments et concessions."),
                "de": [
                    "Soa: Ich kaufe jetzt unverpackt ein, um weniger Müll zu produzieren.",
                    "Lalaina: Das ist gut, aber es ist teurer, oder?",
                    "Soa: Zwar ist es etwas teurer, aber insgesamt lohnt es sich.",
                    "Lalaina: Meiner Meinung nach ist das Hauptproblem die Zeit. Ich habe sie nicht.",
                    "Soa: Einverstanden, aber man könnte eine Stunde pro Woche einplanen.",
                    "Lalaina: Das stimmt. Andererseits gibt es hier nur einen Laden, und der ist weit weg.",
                    "Soa: Wir könnten zusammen fahren, damit wir uns die Fahrt teilen.",
                    "Lalaina: Das hätte den Vorteil, dass wir auch mehr reden. Einverstanden!",
                ],
                "fr": [
                    "Soa : Maintenant j'achète sans emballage, pour produire moins de déchets.",
                    "Lalaina : C'est bien, mais c'est plus cher, non ?",
                    "Soa : Certes c'est un peu plus cher, mais au total cela vaut la peine.",
                    "Lalaina : Selon moi, le problème principal, c'est le temps. Je n'en ai pas.",
                    "Soa : D'accord, mais on pourrait prévoir une heure par semaine.",
                    "Lalaina : C'est vrai. D'un autre côté, il n'y a qu'un magasin ici, et il est loin.",
                    "Soa : On pourrait y aller ensemble, pour partager le trajet.",
                    "Lalaina : Cela aurait l'avantage qu'on parlerait plus aussi. D'accord !",
                ],
            },
            "resume": ("Argumenter : annoncer son avis (meiner Meinung nach), "
                       "donner un argument (weil, denn), un exemple (zum "
                       "Beispiel), concéder (zwar … aber, einerseits … "
                       "andererseits), proposer (wir könnten, ich schlage vor)."),
            "essentiel": [
                "Meiner Meinung nach… / Ich finde, dass…",
                "Zwar …, aber … : concéder puis contredire.",
                "Einerseits … andererseits … : ne pas ajouter aber.",
                "Proposer : Wir könnten… / Ich schlage vor, dass…",
                "Demander l'avis : Was hältst du davon?",
            ],
        },
        {
            "cle": "m05-l04",
            "ordre": 4,
            "minutes": 28,
            "titre_de": "Ein Projekt präsentieren",
            "titre_fr": "Présenter un projet",
            "objectifs": [
                "Présenter un projet en quatre étapes.",
                "Employer les connecteurs d'énumération.",
                "Répondre à une objection sans perdre le fil.",
                "Écrire une courte prise de position structurée.",
            ],
            "intro": ("Présenter un projet est une tâche type du B1 à l'oral : "
                      "quatre minutes, un sujet (un projet de quartier, une "
                      "action écologique), et une structure attendue. Cette "
                      "leçon donne cette structure et les formules pour tenir "
                      "le fil."),
            "explication": [
                {"titre": "1. Les quatre étapes",
                 "texte": ("**1. Situation** : *In unserem Stadtteil gibt es "
                           "zu wenige Bäume.* **2. Objectif** : *Unser Ziel "
                           "ist, mehr Bäume zu pflanzen.* **3. Moyens** : *Wir "
                           "wollen Spenden sammeln und die Stadtverwaltung "
                           "fragen.* **4. Appel** : *Machen Sie mit!*")},
                {"titre": "2. Les connecteurs d'énumération",
                 "texte": ("Zuerst (d'abord), dann (ensuite), danach (après "
                           "cela), außerdem (en outre), schließlich (enfin), "
                           "zum Schluss (pour finir). Ils occupent la position "
                           "1 et entraînent l'inversion.")},
                {"titre": "3. Annoncer la structure",
                 "texte": ("*Ich möchte Ihnen unser Projekt vorstellen.* *Ich "
                           "beginne mit der Situation und komme dann zu den "
                           "Zielen.* Cette annonce aide l'auditeur et gagne des "
                           "points à l'examen.")},
                {"titre": "4. Répondre à une objection",
                 "texte": ("*Das ist ein guter Einwand.* (c'est une bonne "
                           "objection) *Ich verstehe Ihre Bedenken, aber …* "
                           "*Das Problem kennen wir; wir haben dafür folgende "
                           "Lösung …* On ne dit jamais simplement « non ».")},
                {"titre": "5. La prise de position écrite",
                 "texte": ("Courte (80-100 mots) : phrase d'introduction avec "
                           "la thèse, deux arguments reliés par außerdem ou "
                           "denn, une concession avec zwar … aber, une "
                           "conclusion avec deshalb ou meiner Meinung nach. "
                           "C'est le format attendu au B1.")},
            ],
            "comparaison_fr": ("La présentation allemande est **explicitement "
                               "structurée** : on annonce le plan, on le suit, "
                               "on le récapitule. Le français tolère davantage "
                               "l'implicite. À l'examen, annoncer la structure "
                               "est noté positivement."),
            "erreurs": [
                {"faux": "Zuerst ich möchte euch begrüßen.",
                 "juste": "Zuerst möchte ich euch begrüßen.",
                 "pourquoi": ("Le connecteur en position 1 entraîne "
                              "l'inversion.")},
                {"faux": "Unser Ziel ist mehr Bäume pflanzen.",
                 "juste": "Unser Ziel ist, mehr Bäume zu pflanzen.",
                 "pourquoi": ("Après *ist* + infinitif, zu est obligatoire.")},
                {"faux": "Ich bin dagegen Ihre Idee.",
                 "juste": "Ich bin gegen Ihre Idee.",
                 "pourquoi": ("dagegen est adverbe ; ici il faut la "
                              "préposition gegen + accusatif.")},
                {"faux": "Schließlich wir haben es geschafft.",
                 "juste": "Schließlich haben wir es geschafft.",
                 "pourquoi": ("Inversion après le connecteur.")},
            ],
            "exceptions": [
                "**zuerst** et **zunächst** sont interchangeables ; zunächst "
                "est plus soutenu.",
                "**außerdem** peut aussi se placer après le verbe : *Wir "
                "brauchen außerdem Geld.*",
                "**einerseits** exige andererseits dans la suite de la phrase, "
                "sinon le balancement reste en suspens.",
            ],
            "vocabulaire": [
                ["vorstellen", "stellte vor, hat vorgestellt", "présenter",
                 "Ich stelle Ihnen das Projekt vor.", "Je vous présente le projet."],
                ["die Präsentation, -en", "", "la présentation",
                 "Die Präsentation dauert fünf Minuten.", "La présentation dure cinq minutes."],
                ["der Vorschlag, -ä+e", "", "la proposition",
                 "Ich habe einen Vorschlag.", "J'ai une proposition."],
                ["vorschlagen", "schlug vor, hat vorgeschlagen", "proposer",
                 "Ich schlage vor, dass wir anfangen.", "Je propose que nous commencions."],
                ["der Einwand, -ä+e", "", "l'objection",
                 "Das ist ein berechtigter Einwand.", "C'est une objection légitime."],
                ["die Bedenken", "", "les réserves", "Ich habe Bedenken.",
                 "J'ai des réserves."],
                ["überzeugen", "überzeugte, hat überzeugt", "convaincre",
                 "Das Argument hat uns überzeugt.", "L'argument nous a convaincus."],
                ["der Beitrag, -ä+e", "", "la contribution",
                 "Jeder Beitrag zählt.", "Chaque contribution compte."],
                ["mitmachen", "machte mit, hat mitgemacht", "participer",
                 "Machen Sie mit!", "Participez !"],
                ["sammeln", "sammelte, hat gesammelt", "collecter",
                 "Wir sammeln Spenden.", "Nous collectons des dons."],
                ["die Spende, -n", "", "le don", "Danke für Ihre Spende.",
                 "Merci pour votre don."],
                ["umsetzen", "setzte um, hat umgesetzt", "mettre en œuvre",
                 "Wir wollen den Plan im Herbst umsetzen.", "Nous voulons mettre le plan en œuvre à l'automne."],
                ["die Zusammenarbeit", "", "la collaboration",
                 "Die Zusammenarbeit funktioniert gut.", "La collaboration fonctionne bien."],
                ["der Erfolg, -e", "", "le succès", "Das Projekt war ein Erfolg.",
                 "Le projet a été un succès."],
                ["zuletzt", "", "en dernier lieu", "Zuletzt möchte ich danken.",
                 "En dernier lieu, je voudrais remercier."],
            ],
            "familles": [
                {"titre": "vorschlagen — proposer",
                 "liste": [("vorschlagen", "proposer"), ("der Vorschlag", "la proposition"),
                           ("die Vorstellung", "la présentation, l'idée"),
                           ("vorstellen", "présenter")]},
                {"titre": "die Arbeit — le travail",
                 "liste": [("die Arbeit", "le travail"), ("der Mitarbeiter", "le collaborateur"),
                           ("die Zusammenarbeit", "la collaboration"),
                           ("bearbeiten", "travailler sur")]},
            ],
            "synonymes": [
                ("der Vorschlag", "die Idee", "la proposition / l'idée"),
                ("der Einwand", "die Kritik", "l'objection / la critique"),
                ("mitmachen", "teilnehmen", "participer — teilnehmen est plus formel"),
            ],
            "antonymes": [
                ("zustimmen", "ablehnen", "approuver / rejeter"),
                ("der Erfolg", "der Misserfolg", "succès / échec"),
                ("zuerst", "zuletzt", "d'abord / en dernier"),
            ],
            "expressions": [
                ["Ich möchte Ihnen … vorstellen.", "Je voudrais vous présenter …", "Ouverture de présentation."],
                ["Kommen wir nun zu …", "Venons-en maintenant à …", "Transition."],
                ["Das ist ein guter Einwand.", "C'est une bonne objection.", "Accueil d'une critique."],
                ["Zusammenfassend kann man sagen, …", "En résumé, on peut dire …", "Clôture."],
                ["Vielen Dank für Ihre Aufmerksamkeit.", "Merci de votre attention.", "Fin de présentation."],
            ],
            "dialogue": {
                "titre": "Vorstellung im Verein",
                "presentation": ("Tsiory présente un projet de jardin partagé "
                                 "au conseil de quartier."),
                "de": [
                    "Tsiory: Ich möchte Ihnen unser Projekt „Grüner Hof“ vorstellen.",
                    "Herr Keller: Bitte, wir hören zu.",
                    "Tsiory: Zuerst die Situation: Der Hof ist leer und wird kaum genutzt.",
                    "Herr Keller: Das stimmt. Und Ihr Ziel?",
                    "Tsiory: Unser Ziel ist, einen Gemeinschaftsgarten zu schaffen, um Nachbarn zusammenzubringen.",
                    "Frau Brand: Und wer bezahlt das?",
                    "Tsiory: Das ist ein guter Einwand. Wir sammeln Spenden und fragen die Stadt um Unterstützung.",
                    "Herr Keller: Gut. Schließlich möchten wir einen Termin im Herbst, um den Plan umzusetzen.",
                ],
                "fr": [
                    "Tsiory : Je voudrais vous présenter notre projet « Cour verte ».",
                    "M. Keller : Je vous en prie, nous écoutons.",
                    "Tsiory : D'abord la situation : la cour est vide et très peu utilisée.",
                    "M. Keller : C'est vrai. Et votre objectif ?",
                    "Tsiory : Notre objectif est de créer un jardin communautaire, pour rapprocher les voisins.",
                    "Mme Brand : Et qui paie ?",
                    "Tsiory : C'est une bonne objection. Nous collectons des dons et demandons un soutien à la ville.",
                    "M. Keller : Bien. Enfin, nous aimerions un rendez-vous à l'automne pour mettre le plan en œuvre.",
                ],
            },
            "resume": ("Présenter un projet en quatre étapes : situation, "
                       "objectif, moyens, appel. Connecteurs : zuerst, dann, "
                       "danach, außerdem, schließlich. Annoncer la structure. "
                       "Accueillir l'objection avant de répondre."),
            "essentiel": [
                "Quatre étapes : Situation – Ziel – Mittel – Aufruf.",
                "Connecteurs en position 1 → inversion.",
                "Unser Ziel ist, … zu … (zu obligatoire).",
                "Accueillir l'objection : Das ist ein guter Einwand.",
                "Clôture : Zusammenfassend … / Vielen Dank.",
            ],
        },
    ],
})


# ===========================================================================
# MODULE 6 — Blick nach vorn
# ===========================================================================
MODULES.append({
    "cle": "m06",
    "numero": 6,
    "titre_de": "Blick nach vorn",
    "titre_fr": "Regard vers l'avenir",
    "resume_fr": ("Parler de l'avenir et de projets, employer le futur I, "
                  "maîtriser la n-Deklination, décrire quelqu'un avec des "
                  "relatives au datif, écrire un courrier de candidature ou "
                  "d'inscription."),
    "chapitre_manuel": "Netzwerk neu B1 — Kap. 6 « Blick nach vorn » (p. 64-73)",
    "grammaire": ("Futur I · n-Deklination · Relativsätze im Dativ mit Präposition"),
    "lecons": [
        {
            "cle": "m06-l01",
            "ordre": 1,
            "minutes": 30,
            "titre_de": "Das Futur I",
            "titre_fr": "Le futur : werden + infinitif",
            "objectifs": [
                "Former le futur I avec werden.",
                "Choisir entre futur I et présent à valeur de futur.",
                "Exprimer une prévision, une promesse, une intention.",
                "Employer les marqueurs temporels du futur.",
            ],
            "intro": ("L'allemand emploie très souvent le **présent** pour "
                      "parler de l'avenir : *Morgen fahre ich nach Berlin.* Le "
                      "futur I (werden + infinitif) sert à marquer une "
                      "**prévision**, une **promesse** ou une **intention** "
                      "forte — pas seulement le futur chronologique."),
            "explication": [
                {"titre": "1. La formation",
                 "texte": ("**werden** conjugué + infinitif en fin de phrase : "
                           "*ich werde kommen*, *du wirst sehen*, *er wird "
                           "gewinnen*, *wir werden arbeiten*. werden est "
                           "irrégulier : werde, wirst, wird, werden, werdet, "
                           "werden.")},
                {"titre": "2. Présent ou futur ?",
                 "texte": ("Avec un marqueur temporel clair (*morgen*, "
                           "*nächste Woche*, *im Sommer*), le présent suffit "
                           "et c'est la forme la plus naturelle. Le futur I "
                           "ajoute une nuance : prévision, promesse, "
                           "supposition.")},
                {"titre": "3. La supposition",
                 "texte": ("*Er wird wohl krank sein.* (il doit être malade, "
                           "sans doute). Avec **wohl**, le futur I exprime une "
                           "hypothèse sur le présent. Très fréquent à l'écrit.")},
                {"titre": "4. La promesse et l'intention",
                 "texte": ("*Ich werde dir helfen.* (je t'aiderai — promesse). "
                           "*Wir werden das Projekt im Herbst starten.* "
                           "(intention ferme). Avec **sicher**, **bestimmt**, "
                           "**vielleicht** pour nuancer : *Das wird sicher "
                           "klappen.*")},
                {"titre": "5. Les marqueurs temporels",
                 "texte": ("morgen, übermorgen, nächste Woche, nächsten Monat, "
                           "nächstes Jahr, in zwei Jahren, bald, später, in "
                           "Zukunft, demnächst. Attention : *nächste Woche* "
                           "sans préposition (accusatif adverbial).")},
            ],
            "comparaison_fr": ("Le français emploie systématiquement un futur "
                               "morphologique. L'allemand préfère le présent + "
                               "marqueur temporel, et réserve werden à la "
                               "nuance de prévision. Un francophone qui met "
                               "werden partout sonne artificiel."),
            "erreurs": [
                {"faux": "Ich werde morgen nach Berlin gefahren.",
                 "juste": "Ich werde morgen nach Berlin fahren.",
                 "pourquoi": ("Futur I = werden + **infinitif**, jamais "
                              "participe.")},
                {"faux": "Ich werde sein glücklich.",
                 "juste": "Ich werde glücklich sein.",
                 "pourquoi": ("L'infinitif se place en fin de phrase.")},
                {"faux": "Morgen ich fahre nach Berlin.",
                 "juste": "Morgen fahre ich nach Berlin.",
                 "pourquoi": ("Le marqueur en position 1 entraîne "
                              "l'inversion.")},
                {"faux": "Ich werde haben Zeit.",
                 "juste": "Ich werde Zeit haben.",
                 "pourquoi": ("Ordre werden + complément + infinitif.")},
            ],
            "exceptions": [
                "**werden** sert aussi à former le passif (vu au module 10) : "
                "*Das wird gemacht* — ne pas confondre avec le futur.",
                "Le futur II (*werde gemacht haben*) existe mais est rare ; il "
                "exprime une supposition sur le passé.",
                "Certains verbes expriment déjà l'avenir par eux-mêmes : "
                "*planen*, *vorhaben*, *beabsichtigen*.",
            ],
            "vocabulaire": [
                ["die Zukunft", "", "l'avenir", "In Zukunft möchte ich mehr reisen.",
                 "À l'avenir, je voudrais plus voyager."],
                ["künftig", "", "à l'avenir", "Künftig lerne ich jeden Tag.",
                 "À l'avenir, j'apprendrai chaque jour."],
                ["demnächst", "", "prochainement", "Demnächst eröffnet das Büro.",
                 "Prochainement, le bureau ouvre."],
                ["übermorgen", "", "après-demain", "Übermorgen habe ich frei.",
                 "Après-demain, je suis libre."],
                ["bald", "", "bientôt", "Wir sehen uns bald.", "Nous nous verrons bientôt."],
                ["in absehbarer Zeit", "", "dans un avenir proche",
                 "In absehbarer Zeit ändert sich nichts.", "Dans un avenir proche, rien ne change."],
                ["planen", "plante, hat geplant", "planifier",
                 "Wir planen einen Umzug.", "Nous planifions un déménagement."],
                ["beabsichtigen", "", "avoir l'intention de",
                 "Ich beabsichtige, zu studieren.", "J'ai l'intention d'étudier."],
                ["die Absicht, -en", "", "l'intention", "Das war nicht meine Absicht.",
                 "Ce n'était pas mon intention."],
                ["verwirklichen", "", "réaliser", "Ich werde meine Idee verwirklichen.",
                 "Je réaliserai mon idée."],
                ["hoffen", "", "espérer", "Ich hoffe, dass es klappt.",
                 "J'espère que cela marchera."],
                ["erwarten", "", "s'attendre à", "Ich erwarte eine Antwort.",
                 "J'attends une réponse."],
                ["sicher", "", "sûr, certain", "Das wird sicher gut.",
                 "Ce sera sûrement bien."],
                ["vielleicht", "", "peut-être", "Vielleicht komme ich später.",
                 "Peut-être que je viendrai plus tard."],
                ["das Vorhaben, -", "", "le projet", "Unser Vorhaben beginnt im Mai.",
                 "Notre projet commence en mai."],
            ],
            "familles": [
                {"titre": "die Zukunft — l'avenir",
                 "liste": [("die Zukunft", "l'avenir"), ("künftig", "à l'avenir"),
                           ("zukünftig", "futur"), ("die Zukunftsplanung", "la planification")]},
                {"titre": "planen — planifier",
                 "liste": [("planen", "planifier"), ("der Plan", "le plan"),
                           ("die Planung", "la planification"),
                           ("unvorhergesehen", "imprévu")]},
            ],
            "synonymes": [
                ("künftig", "in Zukunft", "à l'avenir"),
                ("beabsichtigen", "vorhaben", "avoir l'intention de"),
                ("bald", "demnächst", "bientôt"),
            ],
            "antonymes": [
                ("die Zukunft", "die Vergangenheit", "l'avenir / le passé"),
                ("planen", "improvisieren", "planifier / improviser"),
                ("sicher", "vielleicht", "sûr / peut-être"),
            ],
            "expressions": [
                ["Was hast du vor?", "Qu'as-tu prévu ?", "Question sur les projets."],
                ["Ich habe vor, … zu …", "J'ai l'intention de …", "Infinitif avec zu."],
                ["Es wird Zeit, dass …", "Il est temps que …", "dass + subjonctif II possible."],
                ["Wenn alles gut geht, …", "Si tout va bien, …", "Formule de prévision."],
                ["Darauf freue ich mich jetzt schon.", "Je m'en réjouis déjà.", "Projet attendu."],
            ],
            "dialogue": {
                "titre": "Pläne für das nächste Jahr",
                "presentation": ("Deux amies parlent de leurs projets à venir, "
                                 "en mêlant présent et futur I."),
                "de": [
                    "Hanta: Und, was hast du nächstes Jahr vor?",
                    "Miora: Ich werde wahrscheinlich nach Hamburg ziehen.",
                    "Hanta: Wirklich? Und was wirst du dort machen?",
                    "Miora: Ich werde ein Praktikum machen und danach studieren.",
                    "Hanta: Das wird sicher anstrengend.",
                    "Miora: Ja, aber ich freue mich darauf. Und du?",
                    "Hanta: Ich bleibe hier. Im Sommer fange ich einen Kurs an.",
                    "Miora: Perfekt. Wir werden uns also öfter sehen, oder?",
                ],
                "fr": [
                    "Hanta : Alors, qu'as-tu prévu pour l'année prochaine ?",
                    "Miora : Je vais probablement déménager à Hambourg.",
                    "Hanta : Vraiment ? Et qu'est-ce que tu feras là-bas ?",
                    "Miora : Je ferai un stage, puis j'étudierai.",
                    "Hanta : Ce sera sûrement éprouvant.",
                    "Miora : Oui, mais je m'en réjouis. Et toi ?",
                    "Hanta : Je reste ici. En été, je commence une formation.",
                    "Miora : Parfait. On se verra donc plus souvent, non ?",
                ],
            },
            "resume": ("Futur I = werden + infinitif final. Le présent + "
                       "marqueur temporel suffit très souvent pour l'avenir. "
                       "werden exprime aussi la supposition avec wohl et la "
                       "promesse. Attention : werden sert également au passif."),
            "essentiel": [
                "werde, wirst, wird, werden, werdet, werden.",
                "Infinitif à la fin : Ich werde morgen fahren.",
                "Présent + marqueur temporel = futur naturel.",
                "Er wird wohl krank sein = supposition.",
                "Nächste Woche sans préposition.",
            ],
        },
        {
            "cle": "m06-l02",
            "ordre": 2,
            "minutes": 28,
            "titre_de": "Die n-Deklination",
            "titre_fr": "La déclinaison en -n des noms masculins faibles",
            "objectifs": [
                "Reconnaître les noms masculins faibles.",
                "Ajouter -n ou -en aux cas autres que le nominatif.",
                "Employer correctement les adjectifs qui les accompagnent.",
                "Éviter les erreurs de désinence les plus courantes.",
            ],
            "intro": ("Une petite catégorie de noms **masculins** ajoute "
                      "**-n** ou **-en** à presque tous les cas : *der "
                      "Student* → *den Studenten*, *dem Studenten*. Ce sont "
                      "souvent des noms de personnes, très fréquents. "
                      "L'erreur est visible immédiatement, donc coûteuse."),
            "explication": [
                {"titre": "1. Quels noms ?",
                 "texte": ("Les masculins en **-e** désignant des êtres "
                           "vivants : der Junge, der Kunde, der Kollege, der "
                           "Neffe, der Löwe. Les masculins en **-ent**, "
                           "**-ant**, **-ist**, **-at**, **-oge**, **-graf** : "
                           "der Student, der Praktikant, der Tourist, der "
                           "Diplomat, der Biologe, der Fotograf. Et : der "
                           "Mensch, der Herr, der Bauer, der Nachbar.")},
                {"titre": "2. La règle",
                 "texte": ("Nominatif singulier : forme de base (*der "
                           "Student*). Tous les autres cas du singulier et "
                           "**tout le pluriel** prennent -en (ou -n si le nom "
                           "finit déjà par -e) : *den Studenten*, *dem "
                           "Studenten*, *des Studenten*, *die Studenten*.")},
                {"titre": "3. Les exceptions en -ns",
                 "texte": ("**der Name**, **der Gedanke**, **der Glaube**, "
                           "**der Friede**, **der Wille**, **der Samen** "
                           "prennent -ns au génitif singulier : *des Namens*, "
                           "*des Gedankens*. Au pluriel, ils suivent la règle "
                           "générale.")},
                {"titre": "4. L'adjectif devant un nom faible",
                 "texte": ("L'adjectif suit la déclinaison faible dès que le "
                           "déterminant est défini : *der junge Kollege* / "
                           "*den jungen Kollegen* / *dem jungen Kollegen*. Le "
                           "nom et l'adjectif portent tous deux la marque "
                           "faible.")},
                {"titre": "5. Le piège du pluriel",
                 "texte": ("Beaucoup d'apprenants écrivent *die Students* ou "
                           "*die Student* par analogie avec l'anglais. En "
                           "allemand, le pluriel de Student est **Studenten** — "
                           "la marque du faible s'applique aussi au nominatif "
                           "pluriel.")},
            ],
            "comparaison_fr": ("Le français ne connaît pas cette classe : "
                               "« l'étudiant » ne change pas de forme selon la "
                               "fonction. L'allemand, lui, modifie le nom "
                               "lui-même — d'où l'impression de double "
                               "déclinaison (déterminant + nom + adjectif)."),
            "erreurs": [
                {"faux": "Ich sehe den Student.",
                 "juste": "Ich sehe den Studenten.",
                 "pourquoi": ("Accusatif d'un nom faible : -en.")},
                {"faux": "Ich helfe dem Junge.",
                 "juste": "Ich helfe dem Jungen.",
                 "pourquoi": ("Datif d'un nom faible en -e : -n.")},
                {"faux": "Die Studenten sprechen mit der Dozent.",
                 "juste": "Die Studenten sprechen mit der Dozentin.",
                 "pourquoi": ("Dozent est masculin faible : mit dem Dozenten. "
                              "Ici, la forme féminine est Dozentin.")},
                {"faux": "Das ist das Auto des Herr Weber.",
                 "juste": "Das ist das Auto des Herrn Weber.",
                 "pourquoi": ("Herr est faible : des Herrn.")},
            ],
            "exceptions": [
                "**der Deutsche** suit aussi la déclinaison en -n : *ein "
                "Deutscher*, *den Deutschen*, *dem Deutschen*.",
                "**das Herz** est irrégulier : des Herzens, dem Herzen, ein "
                "Herz (neutre, mais déclinaison mixte).",
                "**der See** (lac) n'est pas faible ; **der See** (mer) ne "
                "l'est pas non plus mais a un autre pluriel.",
            ],
            "vocabulaire": [
                ["der Kollege, -n", "", "le collègue", "Ich frage den Kollegen.",
                 "Je demande au collègue."],
                ["der Kunde, -n", "", "le client", "Der Kunde hat recht.",
                 "Le client a raison."],
                ["der Praktikant, -en", "", "le stagiaire", "Der Praktikant lernt schnell.",
                 "Le stagiaire apprend vite."],
                ["der Student, -en", "", "l'étudiant", "Die Studenten protestieren.",
                 "Les étudiants protestent."],
                ["der Mensch, -en", "", "l'être humain", "Der Mensch ist ein Gewohnheitstier.",
                 "L'homme est un animal d'habitudes."],
                ["der Junge, -n", "", "le garçon", "Der Junge spielt draußen.",
                 "Le garçon joue dehors."],
                ["der Nachbar, -n", "", "le voisin", "Ich helfe dem Nachbarn.",
                 "J'aide le voisin."],
                ["der Herr, -en", "", "monsieur", "Ich spreche mit dem Herrn.",
                 "Je parle à ce monsieur."],
                ["der Name, -n", "", "le nom", "Der Name des Kunden ist lang.",
                 "Le nom du client est long."],
                ["der Gedanke, -n", "", "la pensée", "Der Gedanke gefällt mir.",
                 "Cette pensée me plaît."],
                ["der Experte, -n", "", "l'expert", "Wir fragen einen Experten.",
                 "Nous demandons à un expert."],
                ["der Zeuge, -n", "", "le témoin", "Der Zeuge sagt die Wahrheit.",
                 "Le témoin dit la vérité."],
                ["der Neffe, -n", "", "le neveu", "Ich besuche meinen Neffen.",
                 "Je rends visite à mon neveu."],
                ["der Biologe, -n", "", "le biologiste", "Der Biologe erklärt das Ökosystem.",
                 "Le biologiste explique l'écosystème."],
                ["der Tourist, -en", "", "le touriste", "Viele Touristen kommen im Sommer.",
                 "Beaucoup de touristes viennent en été."],
            ],
            "familles": [
                {"titre": "der Student — l'étudiant",
                 "liste": [("der Student", "l'étudiant"), ("die Studentin", "l'étudiante"),
                           ("das Studium", "les études"), ("studieren", "étudier")]},
                {"titre": "der Mensch — l'humain",
                 "liste": [("der Mensch", "l'humain"), ("menschlich", "humain (adj.)"),
                           ("die Menschheit", "l'humanité"),
                           ("der Mitmensch", "le prochain")]},
            ],
            "synonymes": [
                ("der Kunde", "der Klient", "le client"),
                ("der Experte", "der Fachmann", "l'expert"),
                ("der Gedanke", "die Idee", "la pensée / l'idée"),
            ],
            "antonymes": [
                ("der Kunde", "der Verkäufer", "le client / le vendeur"),
                ("der Kollege", "der Vorgesetzte", "le collègue / le supérieur"),
                ("der Experte", "der Laie", "l'expert / le profane"),
            ],
            "expressions": [
                ["Ich habe einen Kollegen, der …", "J'ai un collègue qui …", "Relative avec nom faible."],
                ["Der Kunde ist König.", "Le client est roi.", "Proverbe commercial."],
                ["aus menschlicher Sicht", "d'un point de vue humain", "menschlicherseits aussi."],
                ["Das ist mein Gedanke dazu.", "C'est mon avis là-dessus.", "Formule d'opinion."],
                ["Die Studierenden", "les étudiants (collectif)", "Forme inclusive moderne."],
            ],
            "dialogue": {
                "titre": "Im Büro",
                "presentation": ("Une responsable présente le nouveau stagiaire "
                                 "à ses collègues ; les noms faibles défilent."),
                "de": [
                    "Frau Braun: Darf ich Ihnen unseren neuen Praktikanten vorstellen?",
                    "Herr Lang: Ja, gern. Wie heißt der Student denn?",
                    "Frau Braun: Er heißt Aina. Er ist Student an der Uni Antananarivo.",
                    "Herr Lang: Willkommen, Aina. Ich arbeite mit einem Kollegen zusammen, der dich einarbeitet.",
                    "Aina: Sehr nett. Ich habe auch einen Nachbarn, der hier schon gearbeitet hat.",
                    "Frau Braun: Gut. Der Kunde, den du betreust, heißt Herr Sommer. Ich kenne den Herrn seit Jahren.",
                    "Aina: Danke für die Informationen. Ich freue mich auf die Zusammenarbeit mit dem Team.",
                ],
                "fr": [
                    "Mme Braun : Puis-je vous présenter notre nouveau stagiaire ?",
                    "M. Lang : Oui, volontiers. Comment s'appelle l'étudiant ?",
                    "Frau Braun : Il s'appelle Aina. Il est étudiant à l'université d'Antananarivo.",
                    "M. Lang : Bienvenue, Aina. Je travaille avec un collègue qui va te former.",
                    "Aina : Très aimable. J'ai aussi un voisin qui a déjà travaillé ici.",
                    "Mme Braun : Bien. Le client dont tu t'occupes s'appelle M. Sommer. Je connais ce monsieur depuis des années.",
                    "Aina : Merci pour les informations. Je me réjouis de la collaboration avec l'équipe.",
                ],
            },
            "resume": ("Les masculins faibles prennent -n/-en à tous les cas "
                       "sauf le nominatif singulier, et au pluriel. Principaux "
                       "groupes : masculins en -e désignant des êtres vivants, "
                       "en -ent, -ant, -ist, -at, -oge, -graf, plus Mensch, "
                       "Herr, Nachbar. Name et Gedanke font -ns au génitif."),
            "essentiel": [
                "der Student → den/dem/des Studenten, die Studenten.",
                "der Junge → dem Jungen, die Jungen.",
                "der Mensch → den Menschen.",
                "der Herr → des Herrn.",
                "der Name → des Namens.",
            ],
        },
        {
            "cle": "m06-l03",
            "ordre": 3,
            "minutes": 30,
            "titre_de": "Relativsätze mit Präposition",
            "titre_fr": "Les relatives avec préposition et au datif",
            "objectifs": [
                "Former une relative au datif avec ses pronoms.",
                "Place r la préposition en tête de subordonnée relative.",
                "Distinguer dont, auquel, avec lequel en allemand.",
                "Éviter l'emploi du mauvais pronom.",
            ],
            "intro": ("La proposition relative permet d'éviter deux phrases "
                      "courtes : *Das ist der Mann. Ich habe **mit ihm** "
                      "gesprochen* → *Das ist der Mann, **mit dem** ich "
                      "gesprochen habe.* Le pronom relatif prend le cas et la "
                      "préposition qu'exige la fonction du complément."),
            "explication": [
                {"titre": "1. Le tableau des pronoms relatifs",
                 "texte": ("Nominatif : der, die, das, die. Accusatif : den, "
                           "die, das, die. Datif : dem, der, dem, denen. "
                           "Génitif : dessen, deren, dessen, deren. Ils "
                           "ressemblent à l'article défini, sauf le datif "
                           "pluriel (denen) et le génitif.")},
                {"titre": "2. La préposition en tête",
                 "texte": ("Si le verbe exige une préposition, elle passe "
                           "**devant** le pronom relatif : *Das ist die "
                           "Kollegin, **mit der** ich arbeite.* *Der Zug, "
                           "**auf den** ich warte.* *Das Thema, **über das** "
                           "wir sprechen.*")},
                {"titre": "3. Choisir le cas",
                 "texte": ("La fonction dans la subordonnée détermine le cas : "
                           "*Der Mann, **der** dort steht* (sujet → nominatif). "
                           "*Der Mann, **den** ich kenne* (COD → accusatif). "
                           "*Der Mann, **dem** ich helfe* (COI, helfen + datif "
                           "→ datif).")},
                {"titre": "4. Où placer la subordonnée",
                 "texte": ("Après le nom qu'elle détermine (forcément), ou "
                           "détachée après la principale : *Ich habe den "
                           "Kollegen getroffen, **der** neu in der Firma ist.* "
                           "Le verbe conjugué reste à la fin.")},
                {"titre": "5. Relatives et substantivation",
                 "texte": ("*Der, der das gesagt hat, …* (celui qui a dit "
                           "cela). *Das, was ich meine, …* (ce que je veux "
                           "dire). On arrive ainsi aux relatives avec was et "
                           "wo, traitées au module 11.")},
            ],
            "comparaison_fr": ("Le français a des pronoms distincts : qui, "
                               "que, dont, auquel, avec lequel. L'allemand "
                               "réutilise souvent l'article et déplace la "
                               "préposition. « Dont » est le plus délicat : "
                               "*dessen / deren* (génitif) ou préposition + "
                               "pronom selon le verbe."),
            "erreurs": [
                {"faux": "Die Kollegin, mit sie ich arbeite, ist neu.",
                 "juste": "Die Kollegin, mit der ich arbeite, ist neu.",
                 "pourquoi": ("mit exige le datif ; le pronom relatif féminin "
                              "au datif est der.")},
                {"faux": "Der Mann, dem ich gestern gesehen habe, ist mein Nachbar.",
                 "juste": "Der Mann, den ich gestern gesehen habe, ist mein Nachbar.",
                 "pourquoi": ("sehen exige l'accusatif : den.")},
                {"faux": "Das Thema, ich über das spreche, ist wichtig.",
                 "juste": "Das Thema, über das ich spreche, ist wichtig.",
                 "pourquoi": ("Le pronom relatif ouvre la subordonnée, juste "
                              "après la préposition.")},
                {"faux": "Die Leute, mit denen ich rede, sind nett. — mais : Die Leute, mit der ich rede.",
                 "juste": "Die Leute, mit denen ich rede, sind nett.",
                 "pourquoi": ("Datif pluriel : denen.")},
            ],
            "exceptions": [
                "À l'écrit soutenu, le **génitif relatif** remplace la "
                "possession : *Der Autor, **dessen** Buch ich gelesen habe.*",
                "On peut employer **welcher** comme relatif, mais c'est "
                "lourd et rare ; *der* est la norme.",
                "Après un superlatif ou un indéfini, on emploie souvent **wo** "
                "au lieu de la préposition + relatif : *die Stelle, wo ich "
                "arbeite.*",
            ],
            "vocabulaire": [
                ["der/die Verwandte, -n", "", "le/la parent(e)",
                 "Alle Verwandten kommen.", "Tous les parents viennent."],
                ["die Bekanntschaft, -en", "", "la connaissance (personne)",
                 "Ich habe eine neue Bekanntschaft gemacht.", "J'ai fait une nouvelle connaissance."],
                ["der Verein, -e", "", "l'association", "Der Verein, dem ich angehöre, ist klein.",
                 "L'association à laquelle j'appartiens est petite."],
                ["angehören", "", "appartenir à", "Ich gehöre einem Verein an.",
                 "J'appartiens à une association."],
                ["sich kümmern um", "", "s'occuper de", "Ich kümmere mich um die Kinder.",
                 "Je m'occupe des enfants."],
                ["sich verlassen auf", "", "compter sur", "Ich verlasse mich auf dich.",
                 "Je compte sur toi."],
                ["die Aufgabe, -n", "", "la tâche", "Das ist die Aufgabe, die mir gefällt.",
                 "C'est la tâche qui me plaît."],
                ["der Vorschlag, -ä+e", "", "la proposition",
                 "Der Vorschlag, über den wir sprechen, ist gut.", "La proposition dont nous parlons est bonne."],
                ["technisch", "", "technique", "Das ist eine technische Frage.",
                 "C'est une question technique."],
                ["der Bereich, -e", "", "le domaine", "In diesem Bereich arbeite ich gern.",
                 "Dans ce domaine, j'aime travailler."],
                ["zuständig", "", "responsable (de)",
                 "Die Person, die dafür zuständig ist, ist im Urlaub.",
                 "La personne responsable de cela est en vacances."],
                ["die Abteilung, -en", "", "le service, le département",
                 "Die Abteilung, in der ich arbeite, wächst.", "Le service où je travaille grandit."],
                ["der Kollege, -n", "", "le collègue", "Der Kollege, mit dem ich fahre, ist krank.",
                 "Le collègue avec qui je voyage est malade."],
                ["kennenlernen", "", "faire la connaissance de",
                 "Die Kollegin, die ich gestern kennengelernt habe, ist sehr nett.",
                 "La collègue que j'ai rencontrée hier est très sympathique."],
                ["zusammenarbeiten", "", "collaborer",
                 "Die Person, mit der ich zusammenarbeite, ist zuverlässig.",
                 "La personne avec qui je collabore est fiable."],
            ],
            "familles": [
                {"titre": "kennen — connaître",
                 "liste": [("kennen", "connaître"), ("kennenlernen", "faire la connaissance"),
                           ("die Kenntnis", "la connaissance"),
                           ("der Bekannte", "la connaissance (personne)")]},
                {"titre": "die Aufgabe — la tâche",
                 "liste": [("die Aufgabe", "la tâche"), ("aufgeben", "abandonner"),
                           ("die Übergabe", "la transmission"),
                           ("der Aufgabenzettel", "la fiche de tâches")]},
            ],
            "synonymes": [
                ("die Bekanntschaft", "der Kontakt", "la connaissance / le contact"),
                ("zuständig", "verantwortlich", "responsable"),
                ("der Bereich", "die Abteilung", "le domaine / le service"),
            ],
            "antonymes": [
                ("zuständig", "unzuständig", "compétent / incompétent pour"),
                ("der Kollege", "der Vorgesetzte", "le collègue / le supérieur"),
                ("angehören", "verlassen", "appartenir / quitter"),
            ],
            "expressions": [
                ["das ist genau das, was …", "c'est exactement ce qui …", "Relative avec was."],
                ["der Kollege, mit dem ich …", "le collègue avec qui je …", "Structure à reproduire."],
                ["mit dem, was du gesagt hast", "avec ce que tu as dit", "Relative substantivée."],
                ["die Person, die dafür zuständig ist", "la personne responsable", "Très fréquent au travail."],
                ["das Buch, dessen Autor …", "le livre dont l'auteur …", "Génitif relatif."],
            ],
            "dialogue": {
                "titre": "Die neue Kollegin",
                "presentation": ("Un employé présente à sa responsable une "
                                 "nouvelle collègue, en décrivant ses "
                                 "compétences avec des relatives."),
                "de": [
                    "Herr Rabe: Das ist Frau Idé, die ab Montag im Einkauf arbeitet.",
                    "Frau Wolf: Willkommen. Sie sind die Person, von der Herr Rabe gesprochen hat?",
                    "Frau Idé: Ja. Ich komme aus dem Bereich, in dem ich drei Jahre gearbeitet habe.",
                    "Herr Rabe: Sie hat einen Kollegen, der schon bei uns war, nach Tipps gefragt.",
                    "Frau Wolf: Sehr gut. Die Aufgabe, die wir Ihnen geben möchten, ist anspruchsvoll.",
                    "Frau Idé: Das ist genau das, was ich suche.",
                    "Frau Wolf: Dann herzlich willkommen im Team, dem Sie jetzt angehören.",
                ],
                "fr": [
                    "M. Rabe : Voici Mme Idé, qui travaille aux achats à partir de lundi.",
                    "Mme Wolf : Bienvenue. Vous êtes la personne dont M. Rabe a parlé ?",
                    "Mme Idé : Oui. Je viens du service dans lequel j'ai travaillé trois ans.",
                    "M. Rabe : Elle a demandé des conseils à un collègue qui était déjà chez nous.",
                    "Mme Wolf : Très bien. La tâche que nous aimerions vous confier est exigeante.",
                    "Mme Idé : C'est exactement ce que je cherche.",
                    "Mme Wolf : Alors bienvenue dans l'équipe à laquelle vous appartenez maintenant.",
                ],
            },
            "resume": ("Le pronom relatif prend le cas de sa fonction dans la "
                       "subordonnée et la préposition du verbe. Datif : dem, "
                       "der, dem, denen. La préposition passe devant le "
                       "pronom. Le verbe conjugué reste à la fin."),
            "essentiel": [
                "Datifs relatifs : dem, der, dem, denen.",
                "Préposition devant : mit der, auf den, über das.",
                "Le cas suit la fonction, pas le nom de départ.",
                "Génitif : dessen / deren.",
                "Verbe conjugué à la fin de la relative.",
            ],
        },
        {
            "cle": "m06-l04",
            "ordre": 4,
            "minutes": 28,
            "titre_de": "Briefe schreiben",
            "titre_fr": "Écrire des courriers formels et personnels",
            "objectifs": [
                "Distinguer lettre formelle et lettre personnelle.",
                "Employer les formules d'appel et de clôture justes.",
                "Structurer un courrier d'inscription ou de réclamation.",
                "Éviter les anglicismes et les tournures françaises.",
            ],
            "intro": ("Au B1, l'écrit est évalué sur la **capacité à produire un "
                      "message adapté à la situation**. Lettre formelle et "
                      "lettre personnelle suivent deux registres nettement "
                      "différents, avec des formules imposées. Les connaître "
                      "par cœur fait gagner des points sûrs."),
            "explication": [
                {"titre": "1. Les formules d'appel",
                 "texte": ("Formel, destinataire inconnu : *Sehr geehrte Damen "
                           "und Herren,* Formel, connu : *Sehr geehrte Frau "
                           "Sommer,* / *Sehr geehrter Herr Weber,* Personnel : "
                           "*Liebe Anna,* / *Hallo Tom,* / *Lieber Max,* "
                           "Jamais de prénom dans une formule formelle.")},
                {"titre": "2. Les formules de clôture",
                 "texte": ("Formel : *Mit freundlichen Grüßen* (cordialement). "
                           "Personnel : *Liebe Grüße*, *Viele Grüße*, *Bis "
                           "bald*. La signature précède le nom ; le prénom seul "
                           "suffit en personnel.")},
                {"titre": "3. La lettre d'inscription",
                 "texte": ("Trois blocs : ce que je demande et pourquoi ; les "
                           "informations demandées (nom, date, niveau) ; une "
                           "question précise s'il y en a une. Souvent : *Ich "
                           "interessiere mich für den Kurs und möchte mich "
                           "anmelden.*")},
                {"titre": "4. La réclamation",
                 "texte": ("Décrire le problème sans agressivité, rappeler la "
                           "commande, demander une solution : *Leider ist die "
                           "Ware beschädigt angekommen.* *Ich bitte Sie um "
                           "Ersatz.* Le ton reste factuel et poli.")},
                {"titre": "5. Le courriel personnel",
                 "texte": ("Plus libre : *Hallo*, *Liebe*, phrases courtes, "
                           "exclamations, questions directes. Attention : à "
                           "l'examen, le registre est souvent imposé par la "
                           "consigne — il faut le repérer.")},
            ],
            "comparaison_fr": ("Le français aime les longues formules de "
                               "politesse (« Je vous prie d'agréer… »). "
                               "L'allemand est **beaucoup plus court** : deux "
                               "mots suffisent. Une formule française traduite "
                               "littéralement sonne pompeuse ou fautive."),
            "erreurs": [
                {"faux": "Liebe Frau Sommer,",
                 "juste": "Sehr geehrte Frau Sommer,",
                 "pourquoi": ("Liebe s'emploie avec le prénom, jamais avec "
                              "Frau/Herr + nom.")},
                {"faux": "Mit freundlichen Grüssen",
                 "juste": "Mit freundlichen Grüßen",
                 "pourquoi": ("ß après une voyelle longue : Grüßen.")},
                {"faux": "Ich möchte mich für den Kurs anmelden zu können.",
                 "juste": "Ich möchte mich für den Kurs anmelden.",
                 "pourquoi": ("Après un modal, l'infinitif sans zu.")},
                {"faux": "Je vous prie d'agréer → Ich bitte Sie, meine Gefühle zu akzeptieren.",
                 "juste": "Mit freundlichen Grüßen",
                 "pourquoi": ("Aucune traduction littérale de la formule "
                              "française ; l'usage allemand est bref.")},
            ],
            "exceptions": [
                "Un courriel à un collègue proche peut commencer par *Hallo "
                "Frau Braun,* — courant dans les entreprises allemandes.",
                "**Sehr verehrte** est très solennel et réservé aux "
                "personnalités ou aux occasions officielles.",
                "Dans un courriel, l'objet (Betreff) est obligatoire, court "
                "et informatif : *Anmeldung Deutschkurs B1*.",
            ],
            "vocabulaire": [
                ["der Betreff", "", "l'objet (d'un courriel)",
                 "Der Betreff muss kurz sein.", "L'objet doit être court."],
                ["die Anmeldung, -en", "", "l'inscription",
                 "Ihre Anmeldung ist eingegangen.", "Votre inscription a été reçue."],
                ["sich anmelden", "", "s'inscrire",
                 "Ich melde mich für den Kurs an.", "Je m'inscris au cours."],
                ["die Bestellung, -en", "", "la commande",
                 "Meine Bestellung ist nicht angekommen.", "Ma commande n'est pas arrivée."],
                ["die Ware", "", "la marchandise", "Die Ware ist beschädigt.",
                 "La marchandise est endommagée."],
                ["der Ersatz", "", "le remplacement", "Ich bitte um Ersatz.",
                 "Je demande un remplacement."],
                ["die Rechnung, -en", "", "la facture", "Die Rechnung ist falsch.",
                 "La facture est erronée."],
                ["der Termin, -e", "", "le rendez-vous", "Ich kann den Termin nicht wahrnehmen.",
                 "Je ne peux pas honorer le rendez-vous."],
                ["sich entschuldigen", "", "s'excuser", "Ich entschuldige mich für die Verspätung.",
                 "Je m'excuse pour le retard."],
                ["der Grund, -ä+e", "", "la raison", "Aus diesem Grund schreibe ich Ihnen.",
                 "Pour cette raison, je vous écris."],
                ["beiliegen", "lag bei, hat beigelegen", "être joint",
                 "Die Unterlagen liegen bei.", "Les documents sont joints."],
                ["die Rückantwort", "", "la réponse", "Ich freue mich auf Ihre Rückantwort.",
                 "Dans l'attente de votre réponse."],
                ["die Anlage, -n", "", "la pièce jointe", "In der Anlage finden Sie den Lebenslauf.",
                 "Veuillez trouver ci-joint le CV."],
                ["freundlich", "", "aimable", "Vielen Dank für Ihre freundliche Unterstützung.",
                 "Merci pour votre aimable soutien."],
                ["umgehend", "", "immédiat", "Bitte antworten Sie umgehend.",
                 "Veuillez répondre sans délai."],
            ],
            "familles": [
                {"titre": "anmelden — s'inscrire",
                 "liste": [("sich anmelden", "s'inscrire"), ("die Anmeldung", "l'inscription"),
                           ("abmelden", "se désinscrire"), ("die Abmeldung", "la désinscription")]},
                {"titre": "der Grund — la raison",
                 "liste": [("der Grund", "la raison"), ("begründen", "justifier"),
                           ("grundsätzlich", "par principe"),
                           ("aus diesem Grund", "pour cette raison")]},
            ],
            "synonymes": [
                ("die Rückantwort", "die Antwort", "la réponse"),
                ("umgehend", "sofort", "immédiatement"),
                ("beiliegen", "angehängt sein", "être joint"),
            ],
            "antonymes": [
                ("sich anmelden", "sich abmelden", "s'inscrire / se désinscrire"),
                ("annehmen", "ablehnen", "accepter / refuser"),
                ("höflich", "unhöflich", "poli / impoli"),
            ],
            "expressions": [
                ["Sehr geehrte Damen und Herren,", "Madame, Monsieur,", "Formule formelle standard."],
                ["Ich schreibe Ihnen wegen …", "Je vous écris au sujet de …", "wegen + génitif."],
                ["In der Anlage finden Sie …", "Veuillez trouver ci-joint …", "Pièce jointe."],
                ["Ich bitte um eine kurze Rückmeldung.", "Je vous prie de me répondre brièvement.", "Demande de réponse."],
                ["Mit freundlichen Grüßen", "Cordialement", "Clôture formelle."],
            ],
            "dialogue": {
                "titre": "Ein Anschreiben prüfen",
                "presentation": ("Yannick fait relire son courriel "
                                 "d'inscription à un cours du soir."),
                "de": [
                    "Yannick: „Hallo Damen und Herren, ich will mich für den Kurs anmelden.“",
                    "Rainer: Der Anfang passt nicht. Bei einer Firma schreibt man „Sehr geehrte“.",
                    "Yannick: Also „Sehr geehrte Damen und Herren,“?",
                    "Rainer: Genau. Und sag, warum du den Kurs brauchst.",
                    "Yannick: „Ich möchte mich für den B1-Kurs anmelden, weil ich die Prüfung machen will.“",
                    "Rainer: Gut. Fehlt noch die Frage nach den Kosten.",
                    "Yannick: „Könnten Sie mir bitte mitteilen, wie hoch die Gebühr ist?“",
                    "Rainer: Perfekt, und dann „Mit freundlichen Grüßen“. Fertig.",
                ],
                "fr": [
                    "Yannick : « Bonjour Mesdames et Messieurs, je veux m'inscrire au cours. »",
                    "Rainer : L'ouverture ne va pas. À une entreprise, on écrit « Sehr geehrte ».",
                    "Yannick : Donc « Sehr geehrte Damen und Herren, » ?",
                    "Rainer : Exactement. Et dis pourquoi tu as besoin du cours.",
                    "Yannick : « Je souhaite m'inscrire au cours B1, parce que je veux passer l'examen. »",
                    "Rainer : Bien. Il manque encore la question du coût.",
                    "Yannick : « Pourriez-vous m'indiquer le montant des frais ? »",
                    "Rainer : Parfait, puis « Mit freundlichen Grüßen ». Terminé.",
                ],
            },
            "resume": ("Lettre formelle : Sehr geehrte Frau/Herr + nom, … Mit "
                       "freundlichen Grüßen. Lettre personnelle : Liebe/Hallo + "
                       "prénom, … Liebe Grüße. Trois blocs : objet et raison, "
                       "informations, demande ou question. Registre imposé par "
                       "la consigne à l'examen."),
            "essentiel": [
                "Sehr geehrte… pour le formel ; Liebe… pour le personnel.",
                "Mit freundlichen Grüßen pour clore.",
                "Objet court et informatif dans un courriel.",
                "Trois blocs : raison, informations, demande.",
                "Aucune traduction littérale des formules françaises.",
            ],
        },
    ],
})
