# -*- coding: utf-8 -*-
"""Programme B1 — modules 10 à 12.

m10 Miteinander          · Passiv Präsens/Präteritum/Perfekt,
                            Passiv mit Modalverb
m11 Stadt, Land, Fluss   · Artikelwörter als Pronomen, irgendein/-welche,
                            Adjektive als Nomen, Relativsätze mit was/wo
m12 Geld regiert die Welt? · je … desto/umso, Partizip II/I als Adjektiv

Contenu **original** : progression et points de grammaire du manuel, textes,
dialogues et exercices écrits pour la plateforme.
"""
from __future__ import annotations

MODULES = []


# ===========================================================================
# MODULE 10 — Miteinander
# ===========================================================================
MODULES.append({
    "cle": "m10",
    "numero": 10,
    "titre_de": "Miteinander",
    "titre_fr": "Vivre ensemble",
    "resume_fr": ("Parler de la vie en société, décrire des processus et des "
                  "règles, employer le passif à tous les temps, expliquer une "
                  "procédure et comprendre un texte administratif."),
    "chapitre_manuel": "Netzwerk neu B1 — Kap. 10 « Miteinander » (p. 116-125)",
    "grammaire": ("Passiv Präsens / Präteritum / Perfekt · "
                  "Passiv mit Modalverb"),
    "lecons": [
        {
            "cle": "m10-l01",
            "ordre": 1,
            "minutes": 32,
            "titre_de": "Das Passiv",
            "titre_fr": "Le passif : présenter l'action sans l'acteur",
            "objectifs": [
                "Former le passif au présent et au prétérit.",
                "Choisir entre actif et passif selon l'intérêt du message.",
                "Employer le passif au parfait.",
                "Reconnaître le complément d'agent avec von.",
            ],
            "intro": ("Le passif met l'**action** au premier plan et "
                      "l'acteur au second : *Das Haus **wird** gebaut* (la "
                      "maison est construite) plutôt que *Die Firma baut das "
                      "Haus*. On l'emploie quand l'acteur est inconnu, "
                      "évident, ou peu important — très fréquent dans les "
                      "textes administratifs et techniques."),
            "explication": [
                {"titre": "1. La formation",
                 "texte": ("**werden** conjugué + **participe II**, en fin de "
                           "phrase : *Das Haus wird gebaut.* *Die Briefe "
                           "werden geschrieben.* werden est le seul auxiliaire "
                           "du passif — jamais sein.")},
                {"titre": "2. Les trois temps",
                 "texte": ("Présent : *wird gebaut*. Prétérit : *wurde "
                           "gebaut*. Parfait : *ist gebaut worden*. Le "
                           "participe du passif est **worden** (et non "
                           "geworden) — la distinction est importante.")},
                {"titre": "3. Le complément d'agent",
                 "texte": ("On ajoute l'acteur avec **von** + datif pour une "
                           "personne, **durch** + accusatif pour un moyen ou "
                           "une cause : *Das Buch wurde **von** einem "
                           "Journalisten geschrieben.* *Der Unfall wurde "
                           "**durch** den Regen verursacht.*")},
                {"titre": "4. Actif ou passif ?",
                 "texte": ("On choisit le passif quand l'acteur est inconnu "
                           "(*Mir wurde geholfen*), évident (*Hier wird "
                           "Deutsch gesprochen*), ou secondaire (*Die "
                           "Ergebnisse werden morgen veröffentlicht*). Sinon "
                           "l'actif est plus direct et plus vivant.")},
                {"titre": "5. Le passif sans werden : sein + participe",
                 "texte": ("**sein + participe II** décrit un **état "
                           "résultant** : *Die Tür ist geschlossen* (la porte "
                           "est fermée — état). À distinguer de *Die Tür wird "
                           "geschlossen* (on la ferme — action). C'est le "
                           "« passif d'état » (Zustandspassiv).")},
            ],
            "comparaison_fr": ("Le français forme le passif avec être + "
                               "participe. L'allemand emploie werden pour "
                               "l'action et sein pour l'état — deux auxiliaires "
                               "pour deux sens. Une seule forme française "
                               "correspond donc à deux formes allemandes."),
            "erreurs": [
                {"faux": "Das Haus ist gebaut (pour « la maison est construite » au sens action).",
                 "juste": "Das Haus wird gebaut.",
                 "pourquoi": ("Action en cours → werden. *ist gebaut* décrit "
                              "l'état résultant.")},
                {"faux": "Das Haus wird gebauen.",
                 "juste": "Das Haus wird gebaut.",
                 "pourquoi": ("Le participe II de bauen est gebaut.")},
                {"faux": "Der Brief worden geschrieben ist.",
                 "juste": "Der Brief ist geschrieben worden.",
                 "pourquoi": ("Au parfait passif, l'ordre est participe + "
                              "worden, précédé de ist.")},
                {"faux": "Das Buch wurde geschrieben von er.",
                 "juste": "Das Buch wurde von ihm geschrieben.",
                 "pourquoi": ("von exige le datif : ihm.")},
            ],
            "exceptions": [
                "Les verbes **intransitifs** ne passent pas au passif "
                "personnel ; on emploie un passif impersonnel : *Es wird hier "
                "viel gearbeitet.*",
                "**bekommen** et **kriegen** forment un « passif du "
                "bénéficiaire » : *Er bekommt das Buch geschenkt.*",
                "Le passif avec **werden** peut devenir futur : *Das Haus "
                "wird gebaut werden.*",
            ],
            "vocabulaire": [
                ["bauen", "", "construire", "Das Haus wird gebaut.",
                 "La maison est en construction."],
                ["reparieren", "", "réparer", "Das Auto wird repariert.",
                 "La voiture est réparée."],
                ["erledigen", "", "achever, régler", "Die Aufgabe wird erledigt.",
                 "La tâche est réglée."],
                ["veröffentlichen", "", "publier", "Der Bericht wird veröffentlicht.",
                 "Le rapport est publié."],
                ["die Verwaltung", "", "l'administration", "Die Verwaltung entscheidet.",
                 "L'administration décide."],
                ["der Antrag, -ä+e", "", "la demande (formelle)",
                 "Der Antrag wird geprüft.", "La demande est examinée."],
                ["genehmigen", "", "approuver", "Der Antrag wurde genehmigt.",
                 "La demande a été approuvée."],
                ["ablehnen", "", "refuser", "Der Antrag wurde abgelehnt.",
                 "La demande a été refusée."],
                ["die Genehmigung", "", "l'autorisation", "Die Genehmigung fehlt noch.",
                 "L'autorisation manque encore."],
                ["der Vorgang, -ä+e", "", "la procédure, le processus",
                 "Der Vorgang dauert drei Wochen.", "La procédure dure trois semaines."],
                ["die Maßnahme, -n", "", "la mesure", "Die Maßnahme wird umgesetzt.",
                 "La mesure est mise en œuvre."],
                ["umsetzen", "", "mettre en œuvre", "Der Plan wird umgesetzt.",
                 "Le plan est mis en œuvre."],
                ["die Regel, -n", "", "la règle", "Die Regeln werden erklärt.",
                 "Les règles sont expliquées."],
                ["verbieten", "verbot, hat verboten", "interdire",
                 "Rauchen ist hier verboten.", "Il est interdit de fumer ici."],
                ["erlauben", "", "permettre", "Fotos sind erlaubt.",
                 "Les photos sont autorisées."],
            ],
            "familles": [
                {"titre": "bauen — construire",
                 "liste": [("bauen", "construire"), ("das Gebäude", "le bâtiment"),
                           ("der Bau", "la construction, le chantier"),
                           ("der Bauarbeiter", "l'ouvrier du bâtiment")]},
                {"titre": "der Antrag — la demande",
                 "liste": [("der Antrag", "la demande"), ("beantragen", "demander"),
                           ("die Beantragung", "la demande (action)"),
                           ("der Antragsteller", "le demandeur")]},
            ],
            "synonymes": [
                ("erledigen", "ausführen", "exécuter"),
                ("genehmigen", "bewilligen", "approuver"),
                ("der Vorgang", "der Prozess", "le processus"),
            ],
            "antonymes": [
                ("genehmigen", "ablehnen", "approuver / refuser"),
                ("erlauben", "verbieten", "permettre / interdire"),
                ("bauen", "abreißen", "construire / démolir"),
            ],
            "expressions": [
                ["Hier wird Deutsch gesprochen.", "Ici on parle allemand.", "Passif sans acteur."],
                ["Das wird gemacht.", "On le fait.", "Passif impersonnel."],
                ["Es wurde beschlossen, dass …", "Il a été décidé que …", "Passif administratif."],
                ["Die Tür ist geschlossen.", "La porte est fermée.", "Passif d'état."],
                ["Das lässt sich machen.", "C'est faisable.", "Alternative au passif."],
            ],
            "dialogue": {
                "titre": "Ein Antrag im Rathaus",
                "presentation": ("Un habitant s'informe du traitement de sa "
                                 "demande auprès d'un agent, qui emploie le "
                                 "passif administratif."),
                "de": [
                    "Herr Andry: Guten Tag, ich habe vor zwei Wochen einen Antrag gestellt.",
                    "Frau Wolf: Einen Moment. Ihr Antrag wird gerade geprüft.",
                    "Herr Andry: Und wie lange dauert das?",
                    "Frau Wolf: Normalerweise wird innerhalb von drei Wochen entschieden.",
                    "Herr Andry: Wird die Genehmigung per Post geschickt?",
                    "Frau Wolf: Ja, und die Unterlagen werden Ihnen zurückgeschickt.",
                    "Herr Andry: Ist der Antrag schon bearbeitet worden?",
                    "Frau Wolf: Noch nicht. Aber er wurde heute an die zuständige Stelle weitergeleitet.",
                ],
                "fr": [
                    "M. Andry : Bonjour, j'ai déposé une demande il y a deux semaines.",
                    "Mme Wolf : Un instant. Votre demande est en cours d'examen.",
                    "M. Andry : Et combien de temps cela prend-il ?",
                    "Mme Wolf : Normalement, la décision est prise dans les trois semaines.",
                    "M. Andry : L'autorisation est-elle envoyée par la poste ?",
                    "Mme Wolf : Oui, et les documents vous seront renvoyés.",
                    "M. Andry : La demande a-t-elle déjà été traitée ?",
                    "Mme Wolf : Pas encore. Mais elle a été transmise aujourd'hui au service compétent.",
                ],
            },
            "resume": ("Passif = werden + participe II. Présent : wird gebaut ; "
                       "prétérit : wurde gebaut ; parfait : ist gebaut worden. "
                       "L'agent se rend par von + datif (personne) ou durch + "
                       "accusatif (moyen). sein + participe II décrit l'état."),
            "essentiel": [
                "werden + participe II, jamais sein pour l'action.",
                "worden au parfait du passif.",
                "von + datif pour la personne ; durch pour le moyen.",
                "sein + participe II = état résultant.",
                "Dans un texte administratif, le passif est la norme.",
            ],
        },
        {
            "cle": "m10-l02",
            "ordre": 2,
            "minutes": 30,
            "titre_de": "Passiv mit Modalverben",
            "titre_fr": "Le passif avec les verbes de modalité",
            "objectifs": [
                "Former werden + participe II + modal à l'infinitif.",
                "Exprimer une possibilité, une obligation au passif.",
                "Placer correctement le groupe final.",
                "Distinguer passif avec modal et passif simple.",
            ],
            "intro": ("« Cela doit être fait », « cela peut être expliqué » : "
                      "ces tournures très fréquentes combinent **passif** et "
                      "**modalité**. La structure est simple, mais l'ordre des "
                      "mots en fin de phrase est le point sensible."),
            "explication": [
                {"titre": "1. La structure",
                 "texte": ("**werden + participe II + modal à l'infinitif** : "
                           "*Die Aufgabe **muss** erledigt **werden**.* *Das "
                           "Problem **kann** gelöst **werden**.* Le modal est "
                           "conjugué en position 2, le groupe *participe + "
                           "werden* va à la fin.")},
                {"titre": "2. La traduction des modaux",
                 "texte": ("**kann** + passif = « peut être » : *Das kann "
                           "gemacht werden.* **muss** = « doit être » : *Das "
                           "muss gemacht werden.* **soll** = « doit être » au "
                           "sens de prescription : *Die Formulare sollen bis "
                           "Freitag abgegeben werden.*")},
                {"titre": "3. Le prétérit",
                 "texte": ("Au prétérit, seul le modal se met au prétérit : "
                           "*Das musste gemacht werden.* *Das konnte erklärt "
                           "werden.* La structure finale reste inchangée.")},
                {"titre": "4. Les formulations impersonnelles",
                 "texte": ("*Es muss noch gesagt werden, dass …* *Hier darf "
                           "nicht geraucht werden.* *Wie kann das verhindert "
                           "werden?* Le sujet *es* peut être absent en "
                           "position 1 s'il y a un complément : *Hier darf "
                           "nicht geraucht werden.*")},
                {"titre": "5. Dire la même chose autrement",
                 "texte": ("Beaucoup de passifs avec modal ont un équivalent "
                           "actif ou une tournure en **sein + zu + "
                           "infinitif** : *Das ist zu machen* (c'est à faire), "
                           "*Das ist leicht zu verstehen* (c'est facile à "
                           "comprendre).")},
            ],
            "comparaison_fr": ("Le français dirait « cela doit être fait » ou "
                               "« il faut le faire ». L'allemand place le "
                               "modal en deuxième position et laisse le "
                               "participe et werden **collés ensemble** à la fin "
                               "— un ordre que le français n'a pas."),
            "erreurs": [
                {"faux": "Die Aufgabe muss erledigt ist werden.",
                 "juste": "Die Aufgabe muss erledigt werden.",
                 "pourquoi": ("Pas de ist : le groupe final est participe + "
                              "werden.")},
                {"faux": "Die Aufgabe muss werden erledigt.",
                 "juste": "Die Aufgabe muss erledigt werden.",
                 "pourquoi": ("L'ordre final est participe puis werden.")},
                {"faux": "Das kann gemacht geworden.",
                 "juste": "Das kann gemacht werden.",
                 "pourquoi": ("Avec un modal, werden reste à l'infinitif.")},
                {"faux": "Hier darf nicht rauchen.",
                 "juste": "Hier darf nicht geraucht werden.",
                 "pourquoi": ("Interdiction générale → passif impersonnel.")},
            ],
            "exceptions": [
                "**lassen sich** + infinitif remplace souvent le passif avec "
                "können : *Das lässt sich reparieren* (= Das kann repariert "
                "werden).",
                "Les verbes de perception (*sehen*, *hören*) forment un passif "
                "avec infinitif : *Das Auto wurde repariert gesehen* — rare.",
                "**brauchen** + passif est peu employé ; préférer *muss nicht*.",
            ],
            "vocabulaire": [
                ["die Pflicht, -en", "", "le devoir", "Die Pflicht wird ernst genommen.",
                 "Le devoir est pris au sérieux."],
                ["die Verpflichtung, -en", "", "l'obligation",
                 "Die Verpflichtung gilt für alle.", "L'obligation vaut pour tous."],
                ["das Verbot, -e", "", "l'interdiction", "Es gibt ein Verbot.",
                 "Il y a une interdiction."],
                ["zulässig", "", "autorisé", "Das ist nicht zulässig.",
                 "Ce n'est pas autorisé."],
                ["erforderlich", "", "requis", "Eine Unterschrift ist erforderlich.",
                 "Une signature est requise."],
                ["die Vorschrift, -en", "", "la prescription",
                 "Die Vorschriften müssen beachtet werden.", "Les prescriptions doivent être respectées."],
                ["beachten", "", "respecter, observer",
                 "Die Fristen sind zu beachten.", "Les délais sont à respecter."],
                ["verantwortlich", "", "responsable", "Wer ist dafür verantwortlich?",
                 "Qui en est responsable ?"],
                ["der Ablauf, -ä+e", "", "le déroulement", "Der Ablauf wird erklärt.",
                 "Le déroulement est expliqué."],
                ["die Zuständigkeit", "", "la compétence (administrative)",
                 "Die Zuständigkeit liegt beim Amt.", "La compétence relève du service."],
                ["einreichen", "", "déposer (un dossier)", "Der Antrag muss eingereicht werden.",
                 "La demande doit être déposée."],
                ["ausfüllen", "", "remplir", "Das Formular muss ausgefüllt werden.",
                 "Le formulaire doit être rempli."],
                ["die Frist, -en", "", "le délai", "Die Frist muss eingehalten werden.",
                 "Le délai doit être respecté."],
                ["unterzeichnen", "", "signer", "Das Dokument ist zu unterzeichnen.",
                 "Le document est à signer."],
                ["die Stelle", "", "le service, l'organisme", "Die zuständige Stelle prüft das.",
                 "Le service compétent vérifie cela."],
            ],
            "familles": [
                {"titre": "die Pflicht — le devoir",
                 "liste": [("die Pflicht", "le devoir"), ("verpflichten", "obliger"),
                           ("verpflichtend", "obligatoire"),
                           ("die Pflichtübung", "l'exercice obligatoire")]},
                {"titre": "die Vorschrift — la prescription",
                 "liste": [("die Vorschrift", "la prescription"),
                           ("vorschreiben", "prescrire"),
                           ("die Vorschriften", "les prescriptions"),
                           ("vorschriftsmäßig", "conforme aux règles")]},
            ],
            "synonymes": [
                ("die Vorschrift", "die Regel", "la règle"),
                ("zulässig", "erlaubt", "autorisé"),
                ("einreichen", "abgeben", "déposer / remettre"),
            ],
            "antonymes": [
                ("zulässig", "unzulässig", "autorisé / non autorisé"),
                ("die Pflicht", "das Recht", "le devoir / le droit"),
                ("erforderlich", "freiwillig", "requis / facultatif"),
            ],
            "expressions": [
                ["Das muss gemacht werden.", "Cela doit être fait.", "Passif + modal."],
                ["Das kann nicht verhindert werden.", "Cela ne peut pas être empêché.", "Impuissance."],
                ["Die Frist muss eingehalten werden.", "Le délai doit être respecté.", "Formulation administrative."],
                ["Hier darf nicht geraucht werden.", "Il est interdit de fumer ici.", "Passif impersonnel."],
                ["Das ist zu beachten.", "C'est à prendre en compte.", "sein + zu + infinitif."],
            ],
            "dialogue": {
                "titre": "Eine Formalität",
                "presentation": ("Une employée explique à une nouvelle "
                                 "collaboratrice ce qui doit être fait, au "
                                 "passif avec modal."),
                "de": [
                    "Frau Sommer: Der Antrag muss bis Freitag eingereicht werden.",
                    "Nina: Verstanden. Muss er auch unterschrieben werden?",
                    "Frau Sommer: Ja, und die Anlage kann digital hochgeladen werden.",
                    "Nina: Und was darf nicht vergessen werden?",
                    "Frau Sommer: Die Frist muss eingehalten werden. Sonst muss der Antrag neu gestellt werden.",
                    "Nina: Kann das noch geändert werden, wenn etwas fehlt?",
                    "Frau Sommer: Ja, es kann nachgereicht werden. Aber das dauert länger.",
                    "Nina: Alles klar. Dann fülle ich das Formular gleich aus.",
                ],
                "fr": [
                    "Mme Sommer : La demande doit être déposée avant vendredi.",
                    "Nina : Compris. Doit-elle aussi être signée ?",
                    "Mme Sommer : Oui, et la pièce jointe peut être téléversée.",
                    "Nina : Et qu'est-ce qui ne doit pas être oublié ?",
                    "Frau Sommer : Le délai doit être respecté. Sinon la demande doit être refaite.",
                    "Nina : Cela peut-il encore être modifié s'il manque quelque chose ?",
                    "Frau Sommer : Oui, cela peut être fourni plus tard. Mais cela prend plus de temps.",
                    "Nina : Très bien. Alors je remplis le formulaire tout de suite.",
                ],
            },
            "resume": ("Passif + modal : werden + participe II + modal à "
                       "l'infinitif, le modal conjugué en position 2. Au "
                       "prétérit, seul le modal change. Très courant pour les "
                       "règles : *muss gemacht werden*, *darf nicht geraucht "
                       "werden*."),
            "essentiel": [
                "muss / kann / darf … participe II + werden.",
                "Prétérit : musste … gemacht werden.",
                "Le participe et werden restent collés en fin de phrase.",
                "Équivalent élégant : sein + zu + infinitif.",
                "Interdiction générale : hier darf nicht geraucht werden.",
            ],
        },
        {
            "cle": "m10-l03",
            "ordre": 3,
            "minutes": 28,
            "titre_de": "Regeln und Zusammenleben",
            "titre_fr": "Règles et vie en collectivité",
            "objectifs": [
                "Comprendre un règlement simple.",
                "Exprimer une obligation, une permission, une interdiction.",
                "Négocier une règle dans un groupe.",
                "Écrire un court message pour demander une dérogation.",
            ],
            "intro": ("Vivre ensemble suppose des règles écrites et des "
                      "négociations. Cette leçon apprend à lire un règlement "
                      "(*Hausordnung*), à en parler et à demander une "
                      "exception — compétences utiles en colocation comme à "
                      "l'examen."),
            "explication": [
                {"titre": "1. Les verbes de modalité",
                 "texte": ("**müssen** (devoir), **dürfen** (avoir le droit), "
                           "**sollen** (être censé), **können** (pouvoir), "
                           "**nicht dürfen** (interdiction), **nicht müssen** "
                           "(pas obligé). Nuances essentielles pour lire un "
                           "règlement.")},
                {"titre": "2. Le vocabulaire du règlement",
                 "texte": ("*Es ist untersagt* (il est interdit), *gestattet* "
                           "(autorisé), *erlaubt*, *zulässig* (admissible), "
                           "*Ruhezeiten* (heures de calme), *die Hausordnung* "
                           "(le règlement intérieur), *die Auflage* (la "
                           "condition imposée).")},
                {"titre": "3. Le subjonctif II pour négocier",
                 "texte": ("*Könnten wir das anders regeln?* *Wäre es möglich, "
                           "dass …?* *Ich würde vorschlagen, dass …* Ces "
                           "tournures adoucissent la demande et augmentent les "
                           "chances d'obtenir une exception.")},
                {"titre": "4. Écrire une demande de dérogation",
                 "texte": ("Structure : rappeler la règle, exposer la "
                           "situation, demander l'exception, proposer une "
                           "compensation. *Laut Hausordnung ist … nicht "
                           "erlaubt. Wegen … möchte ich fragen, ob eine "
                           "Ausnahme möglich wäre. Ich könnte …*")},
                {"titre": "5. Les obligations collectives",
                 "texte": ("*Alle müssen …* *Niemand darf …* *Es ist "
                           "verpflichtend, dass …* *Wer …, muss …* Pour "
                           "exprimer un devoir partagé, souvent au passif ou "
                           "avec müssen.")},
            ],
            "comparaison_fr": ("Le français distingue « il faut », « on doit », "
                               "« il est interdit ». L'allemand emploie le "
                               "passif impersonnel : *Es darf nicht geraucht "
                               "werden.* Cette tournure est la norme dans les "
                               "règlements écrits."),
            "erreurs": [
                {"faux": "Hier ist nicht rauchen.",
                 "juste": "Hier ist das Rauchen nicht erlaubt.",
                 "pourquoi": ("On emploie le nom verbal ou le passif.")},
                {"faux": "Ich will eine Ausnahme haben.",
                 "juste": "Ich möchte eine Ausnahme beantragen.",
                 "pourquoi": ("Le registre formel demande möchten et "
                              "beantragen.")},
                {"faux": "Ich muss nicht, aber ich darf.",
                 "juste": "Ich muss nicht, aber ich darf.",
                 "pourquoi": ("Phrase correcte — mais ne pas confondre avec "
                              "*ich darf nicht* (je n'ai pas le droit).")},
                {"faux": "Es ist verboten zu rauchen hier.",
                 "juste": "Es ist hier verboten zu rauchen.",
                 "pourquoi": ("Placement des compléments avant le bloc zu.")},
            ],
            "exceptions": [
                "**untersagt** est plus formel que *verboten*.",
                "**gestattet** est l'équivalent soutenu de *erlaubt*.",
                "Dans une réponse négative polie : *Das ist leider nicht "
                "möglich* plutôt que *nein*.",
            ],
            "vocabulaire": [
                ["die Hausordnung, -en", "", "le règlement intérieur",
                 "Die Hausordnung hängt im Flur.", "Le règlement est affiché dans le couloir."],
                ["die Ruhezeit, -en", "", "les heures de calme",
                 "Die Ruhezeiten sind von 22 bis 7 Uhr.", "Les heures de calme vont de 22 h à 7 h."],
                ["die Ausnahme, -n", "", "l'exception", "Eine Ausnahme ist möglich.",
                 "Une exception est possible."],
                ["beantragen", "", "demander (officiellement)",
                 "Ich möchte eine Ausnahme beantragen.", "Je voudrais demander une exception."],
                ["die Auflage, -n", "", "la condition imposée",
                 "Die Auflage ist streng.", "La condition est stricte."],
                ["der Nachbar, -n", "", "le voisin", "Die Nachbarn beschweren sich.",
                 "Les voisins se plaignent."],
                ["die Rücksicht", "", "la considération", "Bitte mehr Rücksicht!",
                 "Plus de considération, s'il vous plaît !"],
                ["rücksichtsvoll", "", "attentionné", "Sei rücksichtsvoll.",
                 "Sois attentionné."],
                ["die Mülltrennung", "", "le tri des déchets",
                 "Die Mülltrennung ist Pflicht.", "Le tri des déchets est obligatoire."],
                ["der Lärm", "", "le bruit", "Der Lärm stört alle.",
                 "Le bruit dérange tout le monde."],
                ["stören", "", "déranger", "Störe ich?",
                 "Je dérange ?"],
                ["die Vereinbarung, -en", "", "l'accord", "Wir haben eine Vereinbarung.",
                 "Nous avons un accord."],
                ["einhalten", "hielt ein, hat eingehalten", "respecter",
                 "Halten Sie die Regeln ein.", "Respectez les règles."],
                ["die Versammlung, -en", "", "la réunion", "Die Versammlung beginnt um sieben.",
                 "La réunion commence à sept heures."],
                ["abstimmen", "", "voter", "Wir stimmen morgen ab.",
                 "Nous votons demain."],
            ],
            "familles": [
                {"titre": "die Ordnung — l'ordre",
                 "liste": [("die Ordnung", "l'ordre"), ("ordnen", "ordonner"),
                           ("ordentlich", "en ordre"),
                           ("die Hausordnung", "le règlement intérieur")]},
                {"titre": "die Ausnahme — l'exception",
                 "liste": [("die Ausnahme", "l'exception"), ("ausnahmsweise", "exceptionnellement"),
                           ("ausnahmslos", "sans exception"),
                           ("die Sonderregel", "la règle spéciale")]},
            ],
            "synonymes": [
                ("verboten", "untersagt", "interdit"),
                ("erlaubt", "gestattet", "autorisé"),
                ("die Vereinbarung", "der Vertrag", "l'accord / le contrat"),
            ],
            "antonymes": [
                ("erlaubt", "verboten", "autorisé / interdit"),
                ("Rücksicht", "Rücksichtslosigkeit", "considération / sans-gêne"),
                ("ordentlich", "unordentlich", "en ordre / désordonné"),
            ],
            "expressions": [
                ["Laut Hausordnung ist das nicht erlaubt.", "Selon le règlement, ce n'est pas autorisé.", "Rappeler la règle."],
                ["Wäre eine Ausnahme möglich?", "Une exception serait-elle possible ?", "Subjonctif II poli."],
                ["Ich würde vorschlagen, dass …", "Je proposerais que …", "Négociation."],
                ["Das geht leider nicht.", "Malheureusement, ce n'est pas possible.", "Refus poli."],
                ["Wir müssen eine Lösung finden.", "Nous devons trouver une solution.", "Ouverture."],
            ],
            "dialogue": {
                "titre": "Die Hausversammlung",
                "presentation": ("Les habitants d'un immeuble discutent des "
                                 "règles de bruit et de tri."),
                "de": [
                    "Herr Lang: Laut Hausordnung darf ab 22 Uhr kein Lärm mehr sein.",
                    "Frau Idé: Das ist klar, aber ich arbeite bis 23 Uhr.",
                    "Herr Lang: Könnten wir eine Ausnahme für die Küche machen?",
                    "Frau Idé: Das wäre sehr hilfreich. Ich würde dann leiser kochen.",
                    "Frau Wolf: Und die Mülltrennung? Die Regeln müssen eingehalten werden.",
                    "Herr Lang: Einverstanden. Wir hängen ein Schild auf, das allen hilft.",
                    "Frau Idé: Und wir könnten eine Vereinbarung schriftlich festhalten.",
                    "Frau Wolf: Gut. Dann stimmen wir nächste Woche ab.",
                ],
                "fr": [
                    "M. Lang : Selon le règlement, il ne doit plus y avoir de bruit après 22 h.",
                    "Mme Idé : C'est clair, mais je travaille jusqu'à 23 h.",
                    "M. Lang : Pourrions-nous faire une exception pour la cuisine ?",
                    "Mme Idé : Ce serait très utile. Je cuisinerais alors plus discrètement.",
                    "Mme Wolf : Et le tri des déchets ? Les règles doivent être respectées.",
                    "M. Lang : D'accord. Nous afficherons un panneau qui aidera tout le monde.",
                    "Mme Idé : Et nous pourrions formaliser un accord par écrit.",
                    "Mme Wolf : Bien. Alors nous voterons la semaine prochaine.",
                ],
            },
            "resume": ("Lire un règlement : müssen, dürfen, nicht dürfen, "
                       "verboten, erlaubt, untersagt. Négocier avec le "
                       "subjonctif II : Wäre es möglich…? Ich würde "
                       "vorschlagen… Demander une dérogation : eine Ausnahme "
                       "beantragen."),
            "essentiel": [
                "nicht dürfen = interdiction ; nicht müssen = pas obligatoire.",
                "Es ist verboten / untersagt / nicht erlaubt.",
                "Wäre eine Ausnahme möglich ?",
                "Laut Hausordnung … (selon le règlement).",
                "Une demande écrite : règle, situation, demande, compensation.",
            ],
        },
    ],
})


# ===========================================================================
# MODULE 11 — Stadt, Land, Fluss
# ===========================================================================
MODULES.append({
    "cle": "m11",
    "numero": 11,
    "titre_de": "Stadt, Land, Fluss",
    "titre_fr": "Ville, campagne, fleuve",
    "resume_fr": ("Parler de lieux de vie, décrire une région, employer les "
                  "articles comme pronoms, irgendein et irgendwelche, les "
                  "adjectifs substantivés et les relatives avec was et wo."),
    "chapitre_manuel": "Netzwerk neu B1 — Kap. 11 « Stadt, Land, Fluss » (p. 126-135)",
    "grammaire": ("Artikelwörter als Pronomen · irgendein / irgendeine / "
                  "irgendwelche · Adjektive als Nomen · Relativsätze mit was / wo"),
    "lecons": [
        {
            "cle": "m11-l01",
            "ordre": 1,
            "minutes": 28,
            "titre_de": "Artikelwörter als Pronomen",
            "titre_fr": "Les déterminants employés comme pronoms",
            "objectifs": [
                "Employer der/die/das comme pronom autonome.",
                "Utiliser dieser, jener, solcher sans nom.",
                "Distinguer pronom défini et pronom démonstratif.",
                "Éviter la répétition du nom.",
            ],
            "intro": ("En allemand, on peut reprendre un nom par l'article "
                      "défini utilisé **seul** : *Ich nehme das rote Auto, "
                      "**das** ist schöner.* Ces déterminants pronominaux "
                      "remplacent le nom et évitent la répétition — une "
                      "compétence qui distingue un B1 d'un A2."),
            "explication": [
                {"titre": "1. L'article défini pronom",
                 "texte": ("Il reprend un nom déjà nommé ou désigné : *Kennst "
                           "du den Mann? **Den** habe ich gestern gesehen.* "
                           "*Die Bücher? **Die** sind im Regal.* Il porte le "
                           "cas demandé par le verbe.")},
                {"titre": "2. dieser / jener",
                 "texte": ("**dieser** (celui-ci) : *Dieser hier ist besser.* "
                           "**jener** (celui-là) : *Jener dort.* Ils se "
                           "déclinent comme l'article défini et s'emploient "
                           "seuls ou avec un nom.")},
                {"titre": "3. solcher",
                 "texte": ("**solcher** (un tel) : *Solche Bücher lese ich "
                           "gern.* *Ein solcher Fall ist selten.* Il insiste "
                           "sur un type.")},
                {"titre": "4. Les pronoms possessifs",
                 "texte": ("*Meiner ist blau, deiner ist rot.* *Ich habe "
                           "meinen vergessen.* Le possessif employé seul prend "
                           "les mêmes terminaisons que l'article défini.")},
                {"titre": "5. Dans une réponse",
                 "texte": ("Réponse courte sans répéter le nom : *Welchen "
                           "Film möchtest du? — **Den** mit dem Titel …* "
                           "Très fréquent dans les dialogues d'examen.")},
            ],
            "comparaison_fr": ("Le français dirait « celui-ci », « celui-là », "
                               "« le mien ». L'allemand emploie l'article "
                               "défini, un démonstratif ou un possessif, en les "
                               "déclinant. La ressemblance des formes avec "
                               "l'article et l'adjectif demande une attention "
                               "particulière."),
            "erreurs": [
                {"faux": "Kennst du den Mann? — Ja, ich habe gesehen ihn.",
                 "juste": "Kennst du den Mann? — Ja, ich habe ihn gesehen.",
                 "pourquoi": ("Le pronom personnel suit les mêmes règles de "
                              "position.")},
                {"faux": "Kennst du den Mann? — Ja, den habe ich gesehen ihn.",
                 "juste": "Kennst du den Mann? — Ja, den habe ich gesehen.",
                 "pourquoi": ("den remplace déjà le nom : pas de ihn.")},
                {"faux": "Mein ist blau.",
                 "juste": "Meiner ist blau.",
                 "pourquoi": ("Le possessif pronom prend la terminaison de "
                              "l'article : meiner (masc. nom.).")},
                {"faux": "Solch Bücher lese ich.",
                 "juste": "Solche Bücher lese ich.",
                 "pourquoi": ("solcher se décline comme l'adjectif.")},
            ],
            "exceptions": [
                "**derjenige** et **diejenige** (celui qui, celle qui) sont "
                "réservés au style écrit soutenu.",
                "**derselbe** (le même) est distinct de *der gleiche* "
                "(semblable) — attention à la nuance.",
                "Dans la langue parlée, on entend **der** en tant que "
                "démonstratif : *Der ist gut!* (familier).",
            ],
            "vocabulaire": [
                ["die Umgebung", "", "les environs", "Die Umgebung ist grün.",
                 "Les environs sont verts."],
                ["die Gegend, -en", "", "la région, le coin",
                 "Diese Gegend kenne ich nicht.", "Je ne connais pas ce coin."],
                ["der Stadtteil, -e", "", "le quartier", "Der Stadtteil ist ruhig.",
                 "Le quartier est calme."],
                ["das Viertel", "", "le quartier", "Das Viertel ist lebendig.",
                 "Le quartier est animé."],
                ["lokal", "", "local", "Ein lokales Problem.", "Un problème local."],
                ["die Infrastruktur", "", "les infrastructures",
                 "Die Infrastruktur ist gut ausgebaut.", "Les infrastructures sont bien développées."],
                ["die Anbindung", "", "la desserte", "Die Anbindung an den Bus ist gut.",
                 "La desserte en bus est bonne."],
                ["die Wohnung, -en", "", "l'appartement", "Die Wohnung ist teuer.",
                 "L'appartement est cher."],
                ["die Miete, -n", "", "le loyer", "Die Miete steigt jedes Jahr.",
                 "Le loyer augmente chaque année."],
                ["der Vermieter, -", "", "le bailleur", "Der Vermieter wohnt im Haus.",
                 "Le bailleur habite dans l'immeuble."],
                ["der Mieter, -", "", "le locataire", "Die Mieter beschweren sich.",
                 "Les locataires se plaignent."],
                ["die Lage", "", "la situation, l'emplacement",
                 "Die Lage ist zentral.", "L'emplacement est central."],
                ["die Lebensqualität", "", "la qualité de vie",
                 "Die Lebensqualität ist hoch.", "La qualité de vie est élevée."],
                ["öffentlich", "", "public", "Ein öffentlicher Platz.",
                 "Une place publique."],
                ["zugänglich", "", "accessible", "Der Park ist zugänglich.",
                 "Le parc est accessible."],
            ],
            "familles": [
                {"titre": "die Wohnung — l'appartement",
                 "liste": [("die Wohnung", "l'appartement"), ("wohnen", "habiter"),
                           ("der Wohnort", "le lieu de résidence"),
                           ("die Wohngemeinschaft", "la colocation")]},
                {"titre": "die Lage — la situation",
                 "liste": [("die Lage", "la situation"), ("liegen", "se trouver"),
                           ("gelassen", "serein"), ("die Anlage", "l'installation")]},
            ],
            "synonymes": [
                ("die Gegend", "die Region", "la région"),
                ("der Stadtteil", "das Viertel", "le quartier"),
                ("die Miete", "der Mietpreis", "le loyer"),
            ],
            "antonymes": [
                ("die Stadt", "das Land", "la ville / la campagne"),
                ("zentral", "abgelegen", "central / isolé"),
                ("öffentlich", "privat", "public / privé"),
            ],
            "expressions": [
                ["Ich kenne den, den meinst du.", "Je le connais, c'est de lui que tu parles.", "Pronom démonstratif."],
                ["Welchen meinst du? — Den da.", "Lequel veux-tu dire ? — Celui-là.", "Désignation."],
                ["Das ist nicht das, was ich wollte.", "Ce n'est pas ce que je voulais.", "Relative avec was."],
                ["So eine Wohnung finde ich nicht.", "Je ne trouve pas un tel appartement.", "so eine = solch eine."],
                ["Meiner ist besser.", "Le mien est meilleur.", "Possessif pronom."],
            ],
            "dialogue": {
                "titre": "Zwei Wohnungen",
                "presentation": ("Une amie décrit à une autre deux appartements "
                                 "visités, en reprenant les noms par des "
                                 "pronoms."),
                "de": [
                    "Tahiry: Ich habe zwei Wohnungen gesehen. Welche meinst du?",
                    "Rina: Die in der Goethestraße. Ist die nicht zu teuer?",
                    "Tahiry: Ja, aber die andere ist kleiner. Diese hier hat einen Balkon.",
                    "Rina: Und welche Lage ist besser?",
                    "Tahiry: Die in der Goethestraße ist zentraler. Dafür ist die Miete höher.",
                    "Rina: Meine ist billiger, aber ich habe keinen Balkon.",
                    "Tahiry: Solche Wohnungen findet man selten.",
                    "Rina: Dann nimm die mit dem Balkon!",
                ],
                "fr": [
                    "Tahiry : J'ai vu deux appartements. Duquel parles-tu ?",
                    "Rina : Celui de la Goethestraße. N'est-il pas trop cher ?",
                    "Tahiry : Oui, mais l'autre est plus petit. Celui-ci a un balcon.",
                    "Rina : Et lequel a le meilleur emplacement ?",
                    "Tahiry : Celui de la Goethestraße est plus central. En revanche, le loyer est plus élevé.",
                    "Rina : Le mien est moins cher, mais je n'ai pas de balcon.",
                    "Tahiry : On trouve rarement de tels appartements.",
                    "Rina : Alors prends celui avec le balcon !",
                ],
            },
            "resume": ("L'article défini, dieser, jener, solcher et les "
                       "possessifs peuvent s'employer seuls comme pronoms, avec "
                       "les terminaisons de l'article ou de l'adjectif. Ils "
                       "portent le cas demandé par la fonction dans la phrase."),
            "essentiel": [
                "Den habe ich gesehen (pronom défini à l'accusatif).",
                "Meiner, deiner, seiner…",
                "solche Bücher / ein solcher Fall.",
                "Le cas suit la fonction, pas le mot précédent.",
                "En réponse courte, on ne répète pas le nom.",
            ],
        },
        {
            "cle": "m11-l02",
            "ordre": 2,
            "minutes": 28,
            "titre_de": "irgendein und irgendwelche",
            "titre_fr": "irgendein, irgendeine, irgendwelche",
            "objectifs": [
                "Employer irgendein pour une chose non précisée.",
                "Distinguer irgendein et kein.",
                "Placer richtig irgend- dans la phrase.",
                "Nuancer avec irgendwo, irgendwann, irgendwie.",
            ],
            "intro": ("**irgendein** signifie « un quelconque, n'importe quel ». "
                      "Il s'emploie quand on ne veut pas ou ne peut pas "
                      "préciser. C'est aussi une famille de mots très utile : "
                      "*irgendwo* (quelque part), *irgendwann* (un jour), "
                      "*irgendwie* (d'une manière ou d'une autre)."),
            "explication": [
                {"titre": "1. irgendein + nom",
                 "texte": ("*Irgendein* se décline comme *ein* : irgendein "
                           "Buch, irgendeine Stadt, irgendeinen Grund. "
                           "Pluriel : **irgendwelche** Bücher, Städte. Le sens "
                           "est « n'importe lequel, un quelconque ».")},
                {"titre": "2. irgendein ≠ kein",
                 "texte": ("**kein** nie : *Ich habe kein Buch* (je n'ai pas de "
                           "livre). **irgendein** affirme une existence "
                           "indéterminée : *Ich habe irgendein Buch gelesen* "
                           "(j'ai lu un livre, je ne sais plus lequel).")},
                {"titre": "3. La famille irgend-",
                 "texte": ("irgendwo (quelque part), irgendwann (un jour, à un "
                           "moment), irgendwie (d'une façon quelconque), "
                           "irgendwas (quelque chose, familier), irgendwer "
                           "(quelqu'un), irgendwohin (vers un endroit "
                           "quelconque).")},
                {"titre": "4. Emploi dans le doute",
                 "texte": ("*Das ist irgendein Fehler.* (c'est une erreur, je "
                           "ne sais pas laquelle). *Sie wohnt in irgendeinem "
                           "Dorf.* (elle habite dans un village, je ne sais pas "
                           "lequel). Le locuteur marque son ignorance.")},
                {"titre": "5. Emploi méprisant",
                 "texte": ("À l'oral, *irgendein* peut exprimer le dédain : "
                           "*Das war irgendein Typ.* (c'était un type "
                           "quelconque). Le ton indique la nuance — à éviter "
                           "dans un contexte formel.")},
            ],
            "comparaison_fr": ("Le français dit « un quelconque », « n'importe "
                               "quel », « je ne sais plus lequel ». L'allemand "
                               "fusionne tout dans **irgendein** au singulier et "
                               "**irgendwelche** au pluriel, avec la même "
                               "déclinaison que l'article indéfini."),
            "erreurs": [
                {"faux": "Ich habe irgendwelche Buch gelesen.",
                 "juste": "Ich habe irgendein Buch gelesen.",
                 "pourquoi": ("Au singulier : irgendein ; irgendwelche est "
                              "pluriel.")},
                {"faux": "Ich habe irgendein keine Zeit.",
                 "juste": "Ich habe keine Zeit.",
                 "pourquoi": ("irgendein et kein ne se combinent pas.")},
                {"faux": "Er wohnt in irgendein Dorf.",
                 "juste": "Er wohnt in irgendeinem Dorf.",
                 "pourquoi": ("Datif neutre : -em, comme ein → einem.")},
                {"faux": "Sie kommt irgendwann aus Madagaskar.",
                 "juste": "Sie kommt aus Madagaskar.",
                 "pourquoi": ("irgendwo désigne un lieu imprécis ; ici le lieu "
                              "est connu.")},
            ],
            "exceptions": [
                "**irgendjemand** et **irgendwer** sont des variantes "
                "orales de « quelqu'un ».",
                "Devant un adjectif, irgendein garde sa terminaison et "
                "l'adjectif prend -e : *irgendein kleines Problem*.",
                "**irgendetwas** (quelque chose) est plus fréquent que *irgendwas* "
                "dans l'écrit.",
            ],
            "vocabulaire": [
                ["irgendwo", "", "quelque part", "Ich habe es irgendwo gelesen.",
                 "Je l'ai lu quelque part."],
                ["irgendwann", "", "un jour, à un moment", "Irgendwann fahren wir hin.",
                 "Un jour nous y irons."],
                ["irgendwie", "", "d'une façon ou d'une autre",
                 "Irgendwie klappt es immer.", "D'une façon ou d'une autre, ça marche toujours."],
                ["irgendwas", "", "quelque chose (familier)",
                 "Irgendwas stimmt nicht.", "Quelque chose ne va pas."],
                ["irgendwer", "", "quelqu'un (familier)", "Irgendwer hat angerufen.",
                 "Quelqu'un a appelé."],
                ["bestimmt", "", "déterminé, certain", "Es gibt keinen bestimmten Grund.",
                 "Il n'y a pas de raison précise."],
                ["unbestimmt", "", "indéterminé", "Ein unbestimmter Artikel.",
                 "Un article indéfini."],
                ["die Angabe, -n", "", "l'indication", "Ohne genaue Angaben geht es nicht.",
                 "Sans indications précises, ce n'est pas possible."],
                ["genau", "", "précis", "Bitte geben Sie den genauen Ort an.",
                 "Veuillez indiquer le lieu exact."],
                ["vage", "", "vague", "Die Antwort war vage.",
                 "La réponse était vague."],
                ["die Richtung, -en", "", "la direction", "In welche Richtung geht es?",
                 "Dans quelle direction va-t-on ?"],
                ["der Ort, -e", "", "le lieu", "An welchem Ort?",
                 "À quel endroit ?"],
                ["die Stelle", "", "l'endroit", "An dieser Stelle war ein Haus.",
                 "À cet endroit se trouvait une maison."],
                ["draußen", "", "dehors", "Die Kinder spielen draußen.",
                 "Les enfants jouent dehors."],
                ["überall", "", "partout", "Überall gab es Blumen.",
                 "Il y avait des fleurs partout."],
            ],
            "familles": [
                {"titre": "der Ort — le lieu",
                 "liste": [("der Ort", "le lieu"), ("örtlich", "local"),
                           ("der Ortsteil", "le quartier"),
                           ("der Standort", "le site")]},
                {"titre": "genau — précis",
                 "liste": [("genau", "précis"), ("die Genauigkeit", "la précision"),
                           ("ungenau", "imprécis"), ("genaugenommen", "à vrai dire")]},
            ],
            "synonymes": [
                ("irgendwo", "an irgendeinem Ort", "quelque part"),
                ("irgendwann", "zu irgendeiner Zeit", "un jour"),
                ("vage", "unklar", "vague / pas clair"),
            ],
            "antonymes": [
                ("irgendwo", "nirgendwo", "quelque part / nulle part"),
                ("irgendwann", "nie", "un jour / jamais"),
                ("genau", "ungenau", "précis / imprécis"),
            ],
            "expressions": [
                ["Irgendetwas stimmt hier nicht.", "Quelque chose ne va pas ici.", "Soupçon."],
                ["Irgendwann schaffe ich das.", "Un jour, j'y arriverai.", "Optimisme."],
                ["Es ist irgendwo in der Nähe.", "C'est quelque part à proximité.", "Localisation vague."],
                ["Irgendwie geht es weiter.", "D'une façon ou d'une autre, ça continue.", "Résilience."],
                ["Ohne genaue Angaben …", "Sans indications précises …", "Formule administrative."],
            ],
            "dialogue": {
                "titre": "Ein unbekannter Ort",
                "presentation": ("Un couple cherche une adresse perdue, en "
                                 "employant irgendwo et irgendwelche."),
                "de": [
                    "Toky: Wir haben uns irgendwo in der Altstadt verabredet.",
                    "Miora: Irgendwo? Das hilft mir nicht.",
                    "Toky: In irgendeiner Gasse mit einem Brunnen. Ich habe es vergessen.",
                    "Miora: Irgendwer hat uns bestimmt gesehen. Frag doch den Mann dort.",
                    "Toky: Entschuldigung, gibt es hier irgendeinen Brunnen?",
                    "Passant: Ja, irgendwo hinter der Kirche. Fragen Sie im Café.",
                    "Miora: Und wie finden wir das?",
                    "Toky: Irgendwie schaffen wir das. Komm!",
                ],
                "fr": [
                    "Toky : Nous nous sommes donné rendez-vous quelque part dans la vieille ville.",
                    "Miora : Quelque part ? Cela ne m'aide pas.",
                    "Toky : Dans une ruelle avec une fontaine. J'ai oublié.",
                    "Miora : Quelqu'un nous a sûrement vus. Demande donc à cet homme.",
                    "Toky : Excusez-moi, y a-t-il une fontaine quelque part ici ?",
                    "Passant : Oui, quelque part derrière l'église. Demandez au café.",
                    "Miora : Et comment trouve-t-on ?",
                    "Toky : D'une façon ou d'une autre, on y arrivera. Viens !",
                ],
            },
            "resume": ("irgendein (singulier) et irgendwelche (pluriel) "
                       "désignent une chose non précisée. La famille irgend- "
                       "couvre le lieu, le temps et la manière : irgendwo, "
                       "irgendwann, irgendwie. À ne pas confondre avec kein."),
            "essentiel": [
                "irgendein Buch / irgendwelche Bücher.",
                "Déclinaison identique à ein.",
                "irgendwo, irgendwann, irgendwie, irgendwas.",
                "irgendein ≠ kein.",
                "Le ton peut exprimer le mépris à l'oral.",
            ],
        },
        {
            "cle": "m11-l03",
            "ordre": 3,
            "minutes": 28,
            "titre_de": "Adjektive als Nomen",
            "titre_fr": "Les adjectifs substantivés",
            "objectifs": [
                "Décliner un adjectif employé comme nom.",
                "Distinguer les formes avec et sans article.",
                "Employer Deutsche, Bekannte, Angestellte correctement.",
                "Neutraliser le genre au neutre singulier.",
            ],
            "intro": ("*Der Alte*, *die Schöne*, *das Neue* : l'allemand peut "
                      "substantiver n'importe quel adjectif. Il garde alors les "
                      "terminaisons de l'adjectif, **pas** celles du nom. Ces "
                      "formes sont très fréquentes (nationalités, personnes) et "
                      "souvent mal déclinées par les apprenants."),
            "explication": [
                {"titre": "1. Le principe",
                 "texte": ("L'adjectif substantivé se décline **comme un "
                           "adjectif** : *der Bekannte, den Bekannten, dem "
                           "Bekannten*. Avec ein : *ein Bekannter* (nominatif), "
                           "*einen Bekannten* (accusatif).")},
                {"titre": "2. Nationalités et personnes",
                 "texte": ("*der Deutsche, die Deutsche, die Deutschen* ; *der "
                           "Angestellte, die Angestellte* ; *der Jugendliche, "
                           "die Jugendliche*. Le -e final est porté par le nom "
                           "substantivé lui-même.")},
                {"titre": "3. Le neutre pour les abstractions",
                 "texte": ("*das Neue* (le nouveau), *das Schöne* (le beau), "
                           "*das Wichtigste* (le plus important), *das Letzte* "
                           "(la dernière chose). Ce neutre désigne une notion, "
                           "pas une personne : *Das Schönste ist die Ruhe.*")},
                {"titre": "4. Les formes figées",
                 "texte": ("*etwas Neues*, *nichts Wichtiges*, *alles Gute*, "
                           "*im Allgemeinen*, *im Besonderen*, *von Neuem*. "
                           "Elles suivent les mêmes règles mais sont figées.")},
                {"titre": "5. Les adjectifs après alles, etwas, nichts",
                 "texte": ("Après **alles**, **etwas**, **nichts**, **viel**, "
                           "**wenig**, l'adjectif substantivé prend -es au "
                           "nominatif/accusatif : *alles Gute*, *etwas "
                           "Interessantes*, *nichts Neues*.")},
            ],
            "comparaison_fr": ("Le français substantivise avec l'article « le » : "
                               "« le nouveau », « le pauvre ». L'allemand "
                               "conserve les marques de l'adjectif, d'où des "
                               "formes différentes selon le genre et le cas. "
                               "Les nationalités sont le cas le plus visible."),
            "erreurs": [
                {"faux": "Ich habe ein Bekannte getroffen.",
                 "juste": "Ich habe einen Bekannten getroffen.",
                 "pourquoi": ("Accusatif masculin avec ein : -en.")},
                {"faux": "Die Deutsche sprechen Deutsch.",
                 "juste": "Die Deutschen sprechen Deutsch.",
                 "pourquoi": ("Pluriel de l'adjectif substantivé : -en.")},
                {"faux": "Das wichtigste ist die Gesundheit.",
                 "juste": "Das Wichtigste ist die Gesundheit.",
                 "pourquoi": ("Substantivé neutre : majuscule + -e.")},
                {"faux": "Ich wünsche dir alles gut.",
                 "juste": "Ich wünsche dir alles Gute.",
                 "pourquoi": ("Après alles : -es.")},
            ],
            "exceptions": [
                "**der/die Deutsche** est la seule forme qui ne prenne pas "
                "-e final au nominatif singulier, car elle suit la déclinaison "
                "de l'adjectif comme *der Beamte*.",
                "**der Verwandte** et **der Bekannte** sont des adjectifs "
                "substantivés, pas des noms faibles ordinaires.",
                "**Jugendliche** est souvent employé au pluriel collectif : "
                "*die Jugendlichen*.",
            ],
            "vocabulaire": [
                ["der Bekannte, -n", "", "la connaissance (personne)",
                 "Ein Bekannter von mir wohnt dort.", "Une de mes connaissances habite là."],
                ["der Verwandte, -n", "", "le parent", "Meine Verwandten leben im Ausland.",
                 "Mes parents vivent à l'étranger."],
                ["der Deutsche, -n", "", "l'Allemand", "Ein Deutscher lebt hier.",
                 "Un Allemand habite ici."],
                ["der Ausländer, -", "", "l'étranger", "Viele Ausländer arbeiten hier.",
                 "Beaucoup d'étrangers travaillent ici."],
                ["der Angestellte, -n", "", "l'employé", "Die Angestellten sind zufrieden.",
                 "Les employés sont satisfaits."],
                ["der Jugendliche, -n", "", "le jeune", "Jugendliche brauchen Räume.",
                 "Les jeunes ont besoin d'espaces."],
                ["das Neue", "", "le nouveau", "Das Neue ist oft ungewohnt.",
                 "Le nouveau est souvent inhabituel."],
                ["das Schönste", "", "le plus beau", "Das Schönste war die Reise.",
                 "Le plus beau a été le voyage."],
                ["das Wichtigste", "", "l'essentiel", "Das Wichtigste ist Gesundheit.",
                 "L'essentiel, c'est la santé."],
                ["das Letzte", "", "la dernière chose", "Das Letzte, was ich will, ist Streit.",
                 "La dernière chose que je veux, c'est une dispute."],
                ["alles Gute", "", "tous mes vœux", "Ich wünsche dir alles Gute!",
                 "Je te souhaite tout le meilleur !"],
                ["etwas Interessantes", "", "quelque chose d'intéressant",
                 "Hast du etwas Interessantes gelesen?", "As-tu lu quelque chose d'intéressant ?"],
                ["nichts Neues", "", "rien de nouveau", "Es gibt nichts Neues.",
                 "Il n'y a rien de nouveau."],
                ["im Allgemeinen", "", "en général", "Im Allgemeinen bin ich zufrieden.",
                 "En général, je suis satisfait."],
                ["der Angehörige, -n", "", "le proche (famille)",
                 "Die Angehörigen wurden informiert.", "Les proches ont été informés."],
            ],
            "familles": [
                {"titre": "bekannt — connu",
                 "liste": [("bekannt", "connu"), ("der Bekannte", "la connaissance"),
                           ("bekanntlich", "comme on sait"),
                           ("die Bekanntschaft", "la relation")]},
                {"titre": "neu — nouveau",
                 "liste": [("neu", "nouveau"), ("das Neue", "le nouveau"),
                           ("erneuern", "renouveler"), ("neuerdings", "depuis peu")]},
            ],
            "synonymes": [
                ("der Bekannte", "der Freund", "la connaissance / l'ami"),
                ("das Wichtigste", "das Wesentliche", "l'essentiel"),
                ("der Ausländer", "der Migrant", "l'étranger / le migrant"),
            ],
            "antonymes": [
                ("das Neue", "das Alte", "le nouveau / l'ancien"),
                ("der Deutsche", "der Ausländer", "l'Allemand / l'étranger"),
                ("das Wichtigste", "das Unwichtige", "l'essentiel / l'accessoire"),
            ],
            "expressions": [
                ["Alles Gute!", "Tous mes vœux !", "Formule d'anniversaire."],
                ["Das Schönste kommt noch.", "Le meilleur reste à venir.", "Encouragement."],
                ["Im Allgemeinen ja.", "En général, oui.", "Nuance."],
                ["nichts Neues unter der Sonne", "rien de nouveau sous le soleil", "Citation."],
                ["ein Bekannter von mir", "une de mes connaissances", "Adjectif substantivé."],
            ],
            "dialogue": {
                "titre": "Ein Fest im Viertel",
                "presentation": ("Deux voisines parlent d'une fête de "
                                 "quartier où se croisent toutes sortes de "
                                 "personnes."),
                "de": [
                    "Frau Roth: Warst du auf dem Fest? Es waren viele Bekannte da.",
                    "Frau Diallo: Ja, ich habe einen Deutschen kennengelernt, der aus Hamburg kommt.",
                    "Frau Roth: Und die Jugendlichen? Haben sie geholfen?",
                    "Frau Diallo: Ja, die Angestellten vom Verein auch. Das Schönste war die Musik.",
                    "Frau Roth: Und was ist mit den Verwandten von Herrn Lang?",
                    "Frau Diallo: Die sind nicht gekommen. Aber das Wichtigste ist: alle waren zufrieden.",
                    "Frau Roth: Stimmt. Alles Gute für das nächste Jahr!",
                ],
                "fr": [
                    "Mme Roth : Tu étais à la fête ? Il y avait beaucoup de connaissances.",
                    "Mme Diallo : Oui, j'ai rencontré un Allemand qui vient de Hambourg.",
                    "Mme Roth : Et les jeunes ? Ils ont aidé ?",
                    "Mme Diallo : Oui, et les employés de l'association aussi. Le plus beau a été la musique.",
                    "Mme Roth : Et les parents de M. Lang ?",
                    "Mme Diallo : Ils ne sont pas venus. Mais l'essentiel, c'est que tous étaient satisfaits.",
                    "Mme Roth : C'est vrai. Tous mes vœux pour l'année prochaine !",
                ],
            },
            "resume": ("Les adjectifs substantivés gardent la déclinaison de "
                       "l'adjectif : der Bekannte / einen Bekannten / die "
                       "Deutschen. Au neutre, ils désignent des notions : das "
                       "Neue, das Wichtigste. Après alles, etwas, nichts : -es."),
            "essentiel": [
                "ein Bekannter, einen Bekannten.",
                "die Deutschen (pluriel en -en).",
                "das Wichtigste, das Schönste.",
                "alles Gute, nichts Neues, etwas Interessantes.",
                "Majuscule obligatoire pour l'adjectif substantivé.",
            ],
        },
        {
            "cle": "m11-l04",
            "ordre": 4,
            "minutes": 28,
            "titre_de": "Relativsätze mit was und wo",
            "titre_fr": "Les relatives avec was et wo",
            "objectifs": [
                "Employer was après alles, nichts, etwas.",
                "Employer wo pour un lieu.",
                "Distinguer wo et wohin.",
                "Éviter le relatif das après un indéfini.",
            ],
            "intro": ("Deux relatifs particuliers : **was** après un pronom "
                      "indéfini (*alles*, *nichts*, *etwas*) et **wo** pour un "
                      "lieu. Ils simplifient beaucoup de phrases et reviennent "
                      "constamment dans les descriptions de villes et de "
                      "logements."),
            "explication": [
                {"titre": "1. was après les indéfinis",
                 "texte": ("Après **alles**, **nichts**, **etwas**, **vieles**, "
                           "**das** (au sens de « ce que »), le relatif est "
                           "**was** : *Das ist alles, **was** ich weiß.* *Es "
                           "gibt nichts, **was** mich stört.*")},
                {"titre": "2. was après un superlatif",
                 "texte": ("*Das Beste, **was** wir machen können, ist warten.* "
                           "Après un superlatif neutre substantivé, le relatif "
                           "est was.")},
                {"titre": "3. wo pour un lieu",
                 "texte": ("*Die Stadt, **wo** ich geboren bin.* *Das Haus, "
                           "**wo** wir wohnen.* On peut aussi employer *in der* "
                           "/ *in dem* : *die Stadt, in der ich geboren bin* — "
                           "plus formel.")},
                {"titre": "4. wo et wohin",
                 "texte": ("**wo** = lieu où l'on est (datif implicite). "
                           "**wohin** = direction vers un lieu (accusatif "
                           "implicite) : *Die Stadt, **wohin** wir fahren.* À "
                           "l'oral, on entend souvent wohin remplacé par wo — "
                           "mais l'écrit distingue.")},
                {"titre": "5. Le relatif en was après « das »",
                 "texte": ("*Ich verstehe nicht, **was** du meinst.* (je ne "
                           "comprends pas ce que tu veux dire). Ici das est "
                           "pronom démonstratif et was introduit une "
                           "subordonnée relative substantive.")},
            ],
            "comparaison_fr": ("Le français emploie « ce qui, ce que » et "
                               "« où ». L'allemand distingue was (chose) et wo "
                               "(lieu) — et n'utilise jamais das après alles, "
                               "contrairement à ce que suggère l'anglais."),
            "erreurs": [
                {"faux": "Das ist alles, das ich weiß.",
                 "juste": "Das ist alles, was ich weiß.",
                 "pourquoi": ("Après alles : was.")},
                {"faux": "Die Stadt, wo ich gehe, ist groß.",
                 "juste": "Die Stadt, wohin ich gehe, ist groß.",
                 "pourquoi": ("Direction → wohin. wo indique le lieu où l'on "
                              "est.")},
                {"faux": "Es gibt nichts, das mich stört.",
                 "juste": "Es gibt nichts, was mich stört.",
                 "pourquoi": ("Après nichts : was.")},
                {"faux": "Das ist das Beste, das wir tun können.",
                 "juste": "Das ist das Beste, was wir tun können.",
                 "pourquoi": ("Après un superlatif neutre : was.")},
            ],
            "exceptions": [
                "Après un nom concret, on emploie **der/die/das**, pas was : "
                "*Das Buch, **das** ich lese.*",
                "**wo** peut remplacer une préposition de lieu à l'oral : "
                "*die Stelle, wo ich arbeite* au lieu de *an der*.",
                "À l'écrit soutenu, **was** peut être remplacé par *dasjenige, "
                "was*.",
            ],
            "vocabulaire": [
                ["der Ort, -e", "", "le lieu", "Der Ort, wo wir uns trafen, war schön.",
                 "L'endroit où nous nous sommes rencontrés était beau."],
                ["die Gegend, -en", "", "la région", "Die Gegend, wo ich wohne, ist ruhig.",
                 "La région où j'habite est calme."],
                ["das Dorf, -ä+e", "", "le village", "Das Dorf, wo meine Oma lebt, ist klein.",
                 "Le village où vit ma grand-mère est petit."],
                ["die Hauptstadt, -ä+e", "", "la capitale", "Die Hauptstadt, wo viele Touristen kommen.",
                 "La capitale où viennent beaucoup de touristes."],
                ["der Fluss, -ü+e", "", "le fleuve, la rivière",
                 "Der Fluss, wo wir schwimmen, ist sauber.", "La rivière où nous nageons est propre."],
                ["die Küste, -n", "", "la côte", "Die Küste, wo wir waren, ist steil.",
                 "La côte où nous étions est escarpée."],
                ["das Gebirge", "", "la montagne (massif)", "Das Gebirge ist im Winter weiß.",
                 "Le massif est blanc en hiver."],
                ["die Landschaft, -en", "", "le paysage", "Die Landschaft ist einmalig.",
                 "Le paysage est unique."],
                ["die Sehenswürdigkeit, -en", "", "le site touristique",
                 "Was sind die Sehenswürdigkeiten der Stadt?", "Quels sont les sites de la ville ?"],
                ["besichtigen", "", "visiter", "Wir besichtigen den Palast.",
                 "Nous visitons le palais."],
                ["die Altstadt", "", "la vieille ville", "Die Altstadt ist erhalten.",
                 "La vieille ville est préservée."],
                ["der Marktplatz, -ä+e", "", "la place du marché",
                 "Der Marktplatz, wo der Markt stattfindet, ist zentral.", "La place où se tient le marché est centrale."],
                ["die Umgebung", "", "les environs", "Die Umgebung ist grün.",
                 "Les environs sont verts."],
                ["entdecken", "", "découvrir", "Wir haben viel entdeckt.",
                 "Nous avons découvert beaucoup de choses."],
                ["die Erinnerung, -en", "", "le souvenir", "Das ist eine schöne Erinnerung.",
                 "C'est un beau souvenir."],
            ],
            "familles": [
                {"titre": "die Stadt — la ville",
                 "liste": [("die Stadt", "la ville"), ("städtisch", "urbain"),
                           ("der Stadtteil", "le quartier"),
                           ("die Altstadt", "la vieille ville")]},
                {"titre": "die Landschaft — le paysage",
                 "liste": [("die Landschaft", "le paysage"), ("landwirtschaftlich", "agricole"),
                           ("die Kulturlandschaft", "le paysage culturel"),
                           ("die Landschaftsform", "la forme du relief")]},
            ],
            "synonymes": [
                ("die Gegend", "die Region", "la région"),
                ("besichtigen", "besuchen", "visiter"),
                ("entdecken", "finden", "découvrir / trouver"),
            ],
            "antonymes": [
                ("die Stadt", "das Land", "la ville / la campagne"),
                ("die Altstadt", "der Neubau", "la vieille ville / le bâtiment neuf"),
                ("berühmt", "unbekannt", "célèbre / inconnu"),
            ],
            "expressions": [
                ["Das ist alles, was ich weiß.", "C'est tout ce que je sais.", "was après alles."],
                ["Es gibt nichts, was fehlt.", "Il ne manque rien.", "was après nichts."],
                ["Die Stadt, wo ich geboren bin, …", "La ville où je suis né…", "wo pour un lieu."],
                ["Das Beste, was passieren kann, …", "Le meilleur qui puisse arriver…", "was après superlatif."],
                ["Ich verstehe nicht, was du meinst.", "Je ne comprends pas ce que tu veux dire.", "Relative substantive."],
            ],
            "dialogue": {
                "titre": "Eine Reise empfehlen",
                "presentation": ("Une amie recommande une région à visiter, "
                                 "avec des relatives en wo et was."),
                "de": [
                    "Vola: Ich suche einen Ort, wo es ruhig ist und gutes Essen gibt.",
                    "Noro: Ich kenne eine Gegend, wo es beides gibt — im Süden, an einem See.",
                    "Vola: Und was ist das Beste, was man dort machen kann?",
                    "Noro: Wandern. Das Dorf, wohin ich jedes Jahr fahre, ist klein und freundlich.",
                    "Vola: Gibt es etwas, was man unbedingt sehen muss?",
                    "Noro: Ja, die Altstadt, wo noch der Markt stattfindet.",
                    "Vola: Das ist alles, was ich wissen wollte. Danke!",
                    "Noro: Dann wünsche ich dir alles Gute für die Reise.",
                ],
                "fr": [
                    "Vola : Je cherche un endroit où il fait calme et où on mange bien.",
                    "Noro : Je connais une région où il y a les deux — au sud, au bord d'un lac.",
                    "Vola : Et quelle est la meilleure chose qu'on puisse y faire ?",
                    "Noro : La randonnée. Le village où je vais chaque année est petit et accueillant.",
                    "Vola : Y a-t-il quelque chose qu'on doit absolument voir ?",
                    "Noro : Oui, la vieille ville, où se tient encore le marché.",
                    "Vola : C'est tout ce que je voulais savoir. Merci !",
                    "Noro : Alors je te souhaite un excellent voyage.",
                ],
            },
            "resume": ("was après alles, nichts, etwas, vieles et les "
                       "superlatifs neutres. wo pour un lieu où l'on est, "
                       "wohin pour la direction. Après un nom concret, on "
                       "garde der/die/das."),
            "essentiel": [
                "alles, was… / nichts, was…",
                "das Beste, was…",
                "die Stadt, wo… / das Dorf, wohin…",
                "Nom concret → der/die/das, jamais was.",
                "« ce que » → was après un démonstratif das.",
            ],
        },
    ],
})


# ===========================================================================
# MODULE 12 — Geld regiert die Welt?
# ===========================================================================
MODULES.append({
    "cle": "m12",
    "numero": 12,
    "titre_de": "Geld regiert die Welt?",
    "titre_fr": "L'argent gouverne-t-il le monde ?",
    "resume_fr": ("Parler d'argent et de consommation, exprimer une "
                  "proportion avec je…desto, employer les participes I et II "
                  "comme adjectifs, décrire une statistique et défendre un "
                  "point de vue économique."),
    "chapitre_manuel": "Netzwerk neu B1 — Kap. 12 « Geld regiert die Welt? » (p. 136-151)",
    "grammaire": ("je … desto / umso · Partizip II und Partizip I als Adjektiv"),
    "lecons": [
        {
            "cle": "m12-l01",
            "ordre": 1,
            "minutes": 30,
            "titre_de": "je … desto",
            "titre_fr": "Exprimer une proportion : je… desto",
            "objectifs": [
                "Former une phrase avec je … desto.",
                "Maîtriser l'ordre des mots dans les deux propositions.",
                "Distinguer je … desto et je … je.",
                "Employer umso comme variante.",
            ],
            "intro": ("« Plus je gagne, plus je dépense. » Cette corrélation "
                      "s'exprime par **je … desto** (ou **je … umso**). C'est "
                      "une structure très appréciée à l'écrit du B1, parce "
                      "qu'elle montre une pensée nuancée — à condition de "
                      "respecter un ordre des mots précis."),
            "explication": [
                {"titre": "1. La structure",
                 "texte": ("**je** + comparatif … , **desto** + comparatif … : "
                           "*Je mehr ich lerne, desto besser verstehe ich.* "
                           "Dans la première partie, le verbe va à la fin ; "
                           "dans la seconde, **desto** occupe la position 1 et "
                           "le verbe suit immédiatement.")},
                {"titre": "2. L'ordre des mots",
                 "texte": ("Proposition **je** : *Je mehr ich arbeite …* "
                           "(je + comparatif + sujet + verbe final). "
                           "Proposition **desto** : *desto müder bin ich* "
                           "(desto + comparatif + verbe + sujet). C'est la "
                           "partie la plus souvent fautive.")},
                {"titre": "3. La variante umso",
                 "texte": ("**umso** est synonyme de desto, souvent considéré "
                           "comme légèrement plus soutenu : *Je länger ich "
                           "warte, umso nervöser werde ich.* On n'écrit pas "
                           "*um desto* dans une phrase.")},
                {"titre": "4. je … je (rare)",
                 "texte": ("On rencontre *je … je* dans un style littéraire : "
                           "*Je länger je mehr.* À éviter à l'examen ; "
                           "préférer je … desto.")},
                {"titre": "5. Les comparatifs irréguliers",
                 "texte": ("*Je mehr … desto besser* (gut), *je weniger … "
                           "desto teurer* (teuer), *je älter … desto ruhiger*. "
                           "Les formes irrégulières du comparatif restent "
                           "irrégulières ici.")},
            ],
            "comparaison_fr": ("Le français dit « plus … plus » ou « plus … "
                               "moins ». L'allemand impose deux éléments "
                               "distincts (**je** et **desto**) et un ordre "
                               "précis — la similitude de sens cache une "
                               "différence de construction."),
            "erreurs": [
                {"faux": "Je mehr ich lerne, desto ich verstehe besser.",
                 "juste": "Je mehr ich lerne, desto besser verstehe ich.",
                 "pourquoi": ("Après desto : comparatif puis verbe puis sujet.")},
                {"faux": "Je mehr ich lerne, desto verstehe ich besser.",
                 "juste": "Je mehr ich lerne, desto besser verstehe ich.",
                 "pourquoi": ("Le comparatif se place immédiatement après "
                              "desto.")},
                {"faux": "Je mehr ich lerne, je besser ich verstehe.",
                 "juste": "Je mehr ich lerne, desto besser verstehe ich.",
                 "pourquoi": ("La paire est je … desto, pas je … je.")},
                {"faux": "Desto mehr ich lerne, desto besser verstehe ich.",
                 "juste": "Je mehr ich lerne, desto besser verstehe ich.",
                 "pourquoi": ("La première partie commence par je.")},
            ],
            "exceptions": [
                "On peut employer **je … umso** au lieu de je … desto.",
                "La proposition je peut être incomplète si le sens est clair : "
                "*Je früher, desto besser.* (plus tôt, mieux c'est).",
                "**desto** seul signifie « d'autant » : *Das ist desto "
                "wichtiger, wenn …*",
            ],
            "vocabulaire": [
                ["das Geld", "", "l'argent", "Geld allein macht nicht glücklich.",
                 "L'argent seul ne fait pas le bonheur."],
                ["verdienen", "", "gagner (de l'argent)", "Sie verdient gut.",
                 "Elle gagne bien."],
                ["ausgeben", "gab aus, hat ausgegeben", "dépenser",
                 "Ich gebe zu viel Geld aus.", "Je dépense trop d'argent."],
                ["sparen", "", "économiser", "Ich spare jeden Monat etwas.",
                 "J'économise chaque mois un peu."],
                ["das Konto, -en", "", "le compte", "Mein Konto ist leer.",
                 "Mon compte est vide."],
                ["die Gebühr, -en", "", "les frais", "Die Gebühr beträgt zehn Euro.",
                 "Les frais s'élèvent à dix euros."],
                ["die Ausgabe, -n", "", "la dépense", "Die Ausgaben steigen.",
                 "Les dépenses augmentent."],
                ["die Einnahme, -n", "", "la recette", "Die Einnahmen sind gesunken.",
                 "Les recettes ont baissé."],
                ["das Einkommen", "", "le revenu", "Das Einkommen ist niedrig.",
                 "Le revenu est bas."],
                ["die Steuer, -n", "", "l'impôt", "Die Steuer wurde gesenkt.",
                 "L'impôt a été réduit."],
                ["der Preis, -e", "", "le prix", "Der Preis ist gestiegen.",
                 "Le prix a augmenté."],
                ["sich leisten", "", "se permettre (financièrement)",
                 "Ich kann mir das nicht leisten.", "Je ne peux pas me le permettre."],
                ["die Schulden", "", "les dettes", "Er hat Schulden.",
                 "Il a des dettes."],
                ["der Kredit, -e", "", "le crédit", "Wir haben einen Kredit aufgenommen.",
                 "Nous avons pris un crédit."],
                ["verzichten auf", "", "renoncer à", "Ich verzichte auf das Auto.",
                 "Je renonce à la voiture."],
            ],
            "familles": [
                {"titre": "zahlen — payer",
                 "liste": [("zahlen", "payer"), ("die Zahlung", "le paiement"),
                           ("bezahlen", "régler"), ("zahlreich", "nombreux")]},
                {"titre": "verdienen — gagner",
                 "liste": [("verdienen", "gagner"), ("der Verdienst", "le gain"),
                           ("die Verdienstmöglichkeit", "les possibilités de revenus"),
                           ("unverdient", "immérité")]},
            ],
            "synonymes": [
                ("das Einkommen", "der Verdienst", "le revenu"),
                ("die Ausgabe", "die Kosten", "la dépense / les coûts"),
                ("sich leisten", "finanzieren", "se permettre / financer"),
            ],
            "antonymes": [
                ("die Einnahme", "die Ausgabe", "recette / dépense"),
                ("sparen", "ausgeben", "économiser / dépenser"),
                ("der Kredit", "die Rückzahlung", "le crédit / le remboursement"),
            ],
            "expressions": [
                ["Je mehr, desto besser.", "Plus il y en a, mieux c'est.", "Formule courte."],
                ["Je früher, desto besser.", "Plus tôt, mieux c'est.", "Encouragement à la rapidité."],
                ["Das ist sein Geld nicht wert.", "Cela ne vaut pas son prix.", "Critique."],
                ["Geld ist nicht alles.", "L'argent n'est pas tout.", "Proverbe."],
                ["Ich kann mir das nicht leisten.", "Je ne peux pas me le permettre.", "Refus financier."],
            ],
            "dialogue": {
                "titre": "Über Geld reden",
                "presentation": ("Deux amis comparent leurs habitudes "
                                 "financières avec je … desto."),
                "de": [
                    "Faly: Je mehr ich verdiene, desto mehr gebe ich aus. Es ist verrückt.",
                    "Rosa: Bei mir ist es ähnlich. Je älter ich werde, desto wichtiger wird das Sparen.",
                    "Faly: Je länger ich darüber nachdenke, desto klarer wird mir das.",
                    "Rosa: Genau. Je weniger man braucht, desto freier ist man.",
                    "Faly: Aber je teurer alles wird, desto schwerer ist das.",
                    "Rosa: Stimmt. Je früher man anfängt, desto besser ist es.",
                    "Faly: Dann fange ich heute an — mit einem kleinen Betrag.",
                    "Rosa: Gut so. Und je mehr man spart, desto ruhiger schläft man.",
                ],
                "fr": [
                    "Faly : Plus je gagne, plus je dépense. C'est fou.",
                    "Rosa : Chez moi, c'est pareil. Plus je vieillis, plus épargner devient important.",
                    "Faly : Plus j'y réfléchis, plus cela me paraît clair.",
                    "Rosa : Exactement. Moins on a besoin, plus on est libre.",
                    "Faly : Mais plus tout devient cher, plus c'est difficile.",
                    "Rosa : C'est vrai. Plus on commence tôt, mieux c'est.",
                    "Faly : Alors je commence aujourd'hui — avec une petite somme.",
                    "Rosa : Bien. Et plus on épargne, plus on dort tranquille.",
                ],
            },
            "resume": ("je + comparatif … , desto/umso + comparatif + verbe + "
                       "sujet. Dans la proposition je, le verbe est en fin de "
                       "proposition. C'est l'ordre de la seconde partie qui "
                       "porte la marque du B1."),
            "essentiel": [
                "Je mehr ich lerne, desto besser verstehe ich.",
                "Après desto : comparatif, puis verbe, puis sujet.",
                "umso = desto, légèrement plus soutenu.",
                "Je früher, desto besser (formule écourtée).",
                "Ne jamais écrire je … je à l'examen.",
            ],
        },
        {
            "cle": "m12-l02",
            "ordre": 2,
            "minutes": 30,
            "titre_de": "Partizip II als Adjektiv",
            "titre_fr": "Le participe passé comme adjectif",
            "objectifs": [
                "Employer un participe II devant un nom.",
                "Distinguer participe et état.",
                "Accorder le participe-adjectif.",
                "Reconnaître les participes courants lexicalisés.",
            ],
            "intro": ("*Die gebaute Brücke*, *das gekaufte Auto* : le participe "
                      "passé s'emploie comme adjectif et se décline. Il apporte "
                      "une information économique, souvent passive, et "
                      "remplace une relative : *die Brücke, die gebaut wurde*."),
            "explication": [
                {"titre": "1. Formation et déclinaison",
                 "texte": ("Participe II + terminaison d'adjectif : *der "
                           "gebaute Bahnhof*, *das gelesene Buch*, *die "
                           "verkauften Karten*. Il se décline selon le genre, "
                           "le cas et le déterminant.")},
                {"titre": "2. Participe ou relative",
                 "texte": ("*Das gebaute Haus* = *das Haus, das gebaut "
                           "wurde*. Le participe est plus court et plus "
                           "formel ; la relative est plus simple à construire. "
                           "À l'écrit du B1, le participe montre une maîtrise "
                           "supérieure.")},
                {"titre": "3. Le sens : passif et achevé",
                 "texte": ("Le participe II employé comme adjectif a presque "
                           "toujours un sens **passif** et **achevé** : *die "
                           "geöffnete Tür* (la porte ouverte — qui a été "
                           "ouverte). Pour un sens actif, on emploie le "
                           "participe I (leçon 3).")},
                {"titre": "4. Les participes lexicalisés",
                 "texte": ("Certains sont devenus de vrais adjectifs : "
                           " bekannt (connu), beliebt (apprécié), verheiratet "
                           "(marié), gebildet (cultivé), berühmt (célèbre), "
                           "gestresst (stressé), interessiert (intéressé).")},
                {"titre": "5. Avec les verbes de modalité",
                 "texte": ("*Gut bezahlte Arbeitsplätze* (des emplois bien "
                           "payés), *viel gelesene Bücher*. L'adverbe se place "
                           "avant le participe : *gut bezahlt*, *schlecht "
                           "bezahlt*, *schnell gelöst*.")},
            ],
            "comparaison_fr": ("Le français emploie aussi le participe passé "
                               "comme adjectif (« la porte ouverte »). La "
                               "différence est la **déclinaison** obligatoire et "
                               "la présence d'un adverbe antéposé qui modifie le "
                               "sens."),
            "erreurs": [
                {"faux": "Das gebaut Haus ist groß.",
                 "juste": "Das gebaute Haus ist groß.",
                 "pourquoi": ("Terminaison d'adjectif obligatoire : -e après "
                              "das.")},
                {"faux": "Die Tür ist geöffnet gewesen.",
                 "juste": "Die Tür ist geöffnet.",
                 "pourquoi": ("Pour l'état, on emploie sein + participe II sans "
                              "auxiliaire supplémentaire.")},
                {"faux": "ein gut bezahlt Arbeitsplatz",
                 "juste": "ein gut bezahlter Arbeitsplatz",
                 "pourquoi": ("L'ensemble gut + participe fonctionne comme un "
                              "adjectif et prend la terminaison.")},
                {"faux": "Die berühmte Künstler lebt hier.",
                 "juste": "Der berühmte Künstler lebt hier.",
                 "pourquoi": ("Künstler est masculin : der.")},
            ],
            "exceptions": [
                "Les verbes de mouvement intransitifs forment souvent un "
                "participe à sens actif : *die angekommene Gruppe* (le groupe "
                "arrivé).",
                "**un-** peut rendre un participe négatif : *die ungeöffnete "
                "Tür* (la porte non ouverte).",
                "Avec les verbes pronominaux, le participe perd son sich : "
                "*die interessierten Studenten*.",
            ],
            "vocabulaire": [
                ["bekannt", "", "connu", "Ein bekanntes Problem.",
                 "Un problème connu."],
                ["beliebt", "", "apprécié", "Eine beliebte Marke.",
                 "Une marque appréciée."],
                ["verheiratet", "", "marié", "Sie ist verheiratet.",
                 "Elle est mariée."],
                ["gebildet", "", "cultivé", "Ein gebildeter Mensch.",
                 "Une personne cultivée."],
                ["gestresst", "", "stressé", "Gestresste Eltern brauchen Ruhe.",
                 "Des parents stressés ont besoin de calme."],
                ["gut bezahlt", "", "bien payé", "Gut bezahlte Berufe sind gefragt.",
                 "Les métiers bien payés sont recherchés."],
                ["die Brücke, -n", "", "le pont", "Die neue Brücke ist fertig.",
                 "Le nouveau pont est terminé."],
                ["die Arbeitsstelle, -n", "", "l'emploi", "Bezahlte Arbeitsstellen sind selten.",
                 "Les emplois rémunérés sont rares."],
                ["der Umsatz, -ä+e", "", "le chiffre d'affaires",
                 "Der Umsatz ist gestiegen.", "Le chiffre d'affaires a augmenté."],
                ["der Gewinn, -e", "", "le bénéfice", "Der Gewinn war niedrig.",
                 "Le bénéfice était faible."],
                ["die Investition, -en", "", "l'investissement",
                 "Die Investition hat sich gelohnt.", "L'investissement en valait la peine."],
                ["die Bilanz, -en", "", "le bilan", "Die Bilanz ist positiv.",
                 "Le bilan est positif."],
                ["gestalten", "", "aménager, concevoir", "Wir gestalten den Garten neu.",
                 "Nous aménageons le jardin autrement."],
                ["die Grundlage, -n", "", "la base", "Das ist die Grundlage für alles.",
                 "C'est la base de tout."],
                ["entscheiden", "", "décider", "Die entschiedene Frage ist wichtig.",
                 "La question tranchée est importante."],
            ],
            "familles": [
                {"titre": "beliebt — apprécié",
                 "liste": [("beliebt", "apprécié"), ("die Beliebtheit", "la popularité"),
                           ("unbeliebt", "impopulaire"),
                           ("beliebter", "plus apprécié")]},
                {"titre": "der Gewinn — le bénéfice",
                 "liste": [("der Gewinn", "le bénéfice"), ("gewinnen", "gagner"),
                           ("der Gewinner", "le gagnant"),
                           ("die Gewinnspanne", "la marge bénéficiaire")]},
            ],
            "synonymes": [
                ("bekannt", "berühmt", "connu / célèbre"),
                ("beliebt", "geschätzt", "apprécié"),
                ("der Gewinn", "der Überschuss", "le bénéfice / l'excédent"),
            ],
            "antonymes": [
                ("bekannt", "unbekannt", "connu / inconnu"),
                ("beliebt", "unbeliebt", "apprécié / impopulaire"),
                ("der Gewinn", "der Verlust", "le bénéfice / la perte"),
            ],
            "expressions": [
                ["gut bezahlt", "bien payé", "Adverbe + participe II."],
                ["ein bekanntes Gesicht", "un visage connu", "Déclinaison neutre."],
                ["unbegründete Angst", "une peur sans fondement", "un- + participe."],
                ["die oben genannte Frist", "le délai mentionné ci-dessus", "Formule administrative."],
                ["wie vereinbart", "comme convenu", "Formule commerciale."],
            ],
            "dialogue": {
                "titre": "Ein Interview über die Wirtschaft",
                "presentation": ("Une journaliste interroge un économiste sur "
                                 "des éléments chiffrés, avec plusieurs "
                                 "participes-adjectifs."),
                "de": [
                    "Journalistin: Die neuen Zahlen sind veröffentlicht. Wie schätzen Sie die Lage ein?",
                    "Ökonom: Der gestiegene Umsatz ist ein gutes Zeichen.",
                    "Journalistin: Und die gesunkenen Investitionen?",
                    "Ökonom: Das ist ein bekanntes Problem. Aber die gut bezahlten Stellen bleiben stabil.",
                    "Journalistin: Gibt es auch unerwartete Entwicklungen?",
                    "Ökonom: Ja, die gestressten Beschäftigten sind eine ernst genommene Frage geworden.",
                    "Journalistin: Das ist eine wichtige Erkenntnis.",
                    "Ökonom: Wie vereinbart schicke ich Ihnen die vollständigen Daten.",
                ],
                "fr": [
                    "Journaliste : Les nouveaux chiffres sont publiés. Comment évaluez-vous la situation ?",
                    "Économiste : Le chiffre d'affaires en hausse est un bon signe.",
                    "Journaliste : Et les investissements en baisse ?",
                    "Économiste : C'est un problème connu. Mais les emplois bien payés restent stables.",
                    "Journaliste : Y a-t-il aussi des évolutions inattendues ?",
                    "Économiste : Oui, les salariés stressés sont devenus une question prise au sérieux.",
                    "Journaliste : C'est un constat important.",
                    "Économiste : Comme convenu, je vous envoie les données complètes.",
                ],
            },
            "resume": ("Participe II + terminaison d'adjectif, devant le nom, "
                       "avec sens passif et achevé. Un adverbe peut le "
                       "modifier : gut bezahlt, schnell gelöst. Il remplace "
                       "une relative : das gebaute Haus = das Haus, das gebaut "
                       "wurde."),
            "essentiel": [
                "Terminaison d'adjectif obligatoire.",
                "Sens passif et achevé.",
                "gut / schlecht + participe II.",
                "un- rend le participe négatif.",
                "Remplace une relative plus longue.",
            ],
        },
        {
            "cle": "m12-l03",
            "ordre": 3,
            "minutes": 30,
            "titre_de": "Partizip I als Adjektiv",
            "titre_fr": "Le participe présent comme adjectif",
            "objectifs": [
                "Former le participe I (infinitif + d).",
                "Employer le participe I devant un nom.",
                "Distinguer participe I et participe II.",
                "Éviter les constructions trop lourdes.",
            ],
            "intro": ("*Der lachende Mann*, *das steigende Wasser*, *eine "
                      "wachsende Zahl* : le participe présent (**Partizip I**) "
                      "décrit une action **en cours**, avec un sens actif. Il "
                      "se forme simplement à partir de l'infinitif + d."),
            "explication": [
                {"titre": "1. La formation",
                 "texte": ("Infinitif + **d** : lachen → **lachend** ; steigen "
                           "→ **steigend** ; wachsen → **wachsend**. Puis on "
                           "ajoute la terminaison d'adjectif : *der lachende "
                           "Mann*, *eine steigende Zahl*.")},
                {"titre": "2. Sens actif et simultané",
                 "texte": ("*Die singenden Kinder* (les enfants qui chantent "
                           "— action en cours). Contrairement au participe II "
                           "(*die gesungenen Lieder*, les chants interprétés), "
                           "le participe I est **actif** et **non achevé**.")},
                {"titre": "3. L'usage économique",
                 "texte": ("Il remplace une relative : *die steigende Zahl* = "
                           "*die Zahl, die steigt*. Très fréquent dans les "
                           "textes de presse et d'analyse : *die wachsende "
                           "Bedeutung*, *der steigende Preis*.")},
                {"titre": "4. Participe I et participe II côte à côte",
                 "texte": ("*Der singende Mann* (qui chante, maintenant) / "
                           "*der gesungene Song* (le chant interprété). *Die "
                           "steigende Temperatur* (qui monte) / *die "
                           "gestiegene Temperatur* (qui a monté).")},
                {"titre": "5. Quand ne pas l'employer",
                 "texte": ("Le participe I peut alourdir une phrase et ne "
                           "convient pas pour une action ponctuelle ou "
                           "habituelle : *der jeden Tag arbeitende Mann* est "
                           "lourd ; préférer une relative. À l'oral, on "
                           "l'emploie rarement plus d'une fois par phrase.")},
            ],
            "comparaison_fr": ("Le français emploie le participe présent "
                               "(« les enfants chantant ») mais le réserve "
                               "souvent à l'écrit. L'allemand l'utilise comme "
                               "un adjectif ordinaire, avec déclinaison et "
                               "place fixe devant le nom."),
            "erreurs": [
                {"faux": "Der lachend Mann kommt.",
                 "juste": "Der lachende Mann kommt.",
                 "pourquoi": ("Terminaison d'adjectif obligatoire : -e après "
                              "der.")},
                {"faux": "Die gestiegene Zahl des Jahres ist gut (pour « la tendance à la hausse »).",
                 "juste": "Die steigende Zahl ist gut.",
                 "pourquoi": ("Le participe II décrit un résultat, pas une "
                              "action en cours.")},
                {"faux": "Ein sehr interessant Buch ist dies.",
                 "juste": "Ein sehr interessantes Buch ist dies.",
                 "pourquoi": ("Participe I employé comme adjectif : "
                              "terminaison -es.")},
                {"faux": "Die laufende Kinder sind laut.",
                 "juste": "Die laufenden Kinder sind laut.",
                 "pourquoi": ("Pluriel avec die : -en.")},
            ],
            "exceptions": [
                "Certains participes I sont lexicalisés : *die Regierung* (le "
                "gouvernement), *der Vorsitzende* (le président), *die "
                "Werbung* (la publicité), *der Reisende* (le voyageur).",
                "**zu + participe I** exprime une nécessité passive : *die zu "
                "lösende Aufgabe* (la tâche à résoudre).",
                "Employé comme adverbe, le participe I reste invariable : *Sie "
                "kam lachend herein.*",
            ],
            "vocabulaire": [
                ["steigend", "", "en hausse", "Die steigenden Preise ärgern alle.",
                 "Les prix en hausse agacent tout le monde."],
                ["sinkend", "", "en baisse", "Die sinkende Nachfrage ist ein Problem.",
                 "La demande en baisse est un problème."],
                ["wachsend", "", "croissant", "Eine wachsende Stadt braucht Wohnungen.",
                 "Une ville croissante a besoin de logements."],
                ["zunehmend", "", "de plus en plus", "Zunehmend kaufen die Leute online.",
                 "De plus en plus, les gens achètent en ligne."],
                ["laufend", "", "en cours", "Die laufenden Kosten sind hoch.",
                 "Les coûts courants sont élevés."],
                ["die Regierung, -en", "", "le gouvernement",
                 "Die Regierung plant Steuersenkungen.", "Le gouvernement prévoit des baisses d'impôts."],
                ["der Vorsitzende, -n", "", "le président (d'organisation)",
                 "Der Vorsitzende eröffnet die Sitzung.", "Le président ouvre la séance."],
                ["die Werbung, -en", "", "la publicité", "Die Werbung beeinflusst uns.",
                 "La publicité nous influence."],
                ["der Reisende, -n", "", "le voyageur", "Reisende sollen pünktlich sein.",
                 "Les voyageurs doivent être ponctuels."],
                ["die Nachfrage", "", "la demande", "Die Nachfrage steigt.",
                 "La demande augmente."],
                ["das Angebot, -e", "", "l'offre", "Das Angebot ist begrenzt.",
                 "L'offre est limitée."],
                ["der Markt, -ä+e", "", "le marché", "Der Markt verändert sich.",
                 "Le marché change."],
                ["die Analyse, -n", "", "l'analyse", "Die Analyse zeigt drei Punkte.",
                 "L'analyse montre trois points."],
                ["der Trend, -s", "", "la tendance", "Der Trend geht nach oben.",
                 "La tendance est à la hausse."],
                ["die Entwicklung, -en", "", "l'évolution", "Die Entwicklung ist positiv.",
                 "L'évolution est positive."],
            ],
            "familles": [
                {"titre": "steigen — monter",
                 "liste": [("steigen", "monter"), ("der Anstieg", "la hausse"),
                           ("steigend", "en hausse"), ("die Steigerung", "l'augmentation")]},
                {"titre": "die Werbung — la publicité",
                 "liste": [("die Werbung", "la publicité"), ("werben", "faire de la publicité"),
                           ("der Werbespot", "le spot publicitaire"),
                           ("die Werbeagentur", "l'agence de publicité")]},
            ],
            "synonymes": [
                ("steigend", "zunehmend", "en hausse / croissant"),
                ("die Entwicklung", "der Trend", "l'évolution / la tendance"),
                ("das Angebot", "die Offerte", "l'offre"),
            ],
            "antonymes": [
                ("steigend", "sinkend", "en hausse / en baisse"),
                ("das Angebot", "die Nachfrage", "l'offre / la demande"),
                ("der Gewinn", "der Verlust", "le bénéfice / la perte"),
            ],
            "expressions": [
                ["die steigende Zahl", "le nombre croissant", "Participle I + adjectif."],
                ["die laufenden Kosten", "les frais courants", "Formule commerciale."],
                ["die zu lösende Aufgabe", "la tâche à résoudre", "zu + participe I."],
                ["Sie kam lachend herein.", "Elle est entrée en riant.", "Participe I adverbe."],
                ["die wachsende Bedeutung", "l'importance croissante", "Formule de presse."],
            ],
            "dialogue": {
                "titre": "Ein Vortrag über den Markt",
                "presentation": ("Une analyste présente des tendances "
                                 "économiques avec des participes I et II."),
                "de": [
                    "Analystin: Die steigende Nachfrage ist der wichtigste Punkt.",
                    "Teilnehmer: Und die sinkenden Preise?",
                    "Analystin: Die sind ein Ergebnis des wachsenden Angebots.",
                    "Teilnehmer: Gibt es auch steigende Kosten?",
                    "Analystin: Ja, die laufenden Kosten sind ein ernstes Thema.",
                    "Teilnehmer: Was empfehlen Sie?",
                    "Analystin: Eine klar formulierte Strategie. Die zu lösenden Probleme sind bekannt.",
                    "Teilnehmer: Danke für die interessante Analyse.",
                ],
                "fr": [
                    "Analyste : La demande croissante est le point le plus important.",
                    "Participant : Et les prix en baisse ?",
                    "Analyste : Ils sont le résultat d'une offre croissante.",
                    "Participant : Y a-t-il aussi des coûts en hausse ?",
                    "Analyste : Oui, les frais courants sont un sujet sérieux.",
                    "Participant : Que recommandez-vous ?",
                    "Analyste : Une stratégie clairement formulée. Les problèmes à résoudre sont connus.",
                    "Participant : Merci pour cette analyse intéressante.",
                ],
            },
            "resume": ("Participe I = infinitif + d, décliné comme un adjectif "
                       "devant le nom. Sens actif et simultané. Il remplace une "
                       "relative : die steigende Zahl = die Zahl, die steigt. "
                       "zu + participe I exprime une nécessité passive."),
            "essentiel": [
                "Infinitif + d : lachend, steigend.",
                "Sens actif et en cours.",
                "Déclinaison obligatoire devant le nom.",
                "zu + participe I = à faire.",
                "S'emploie surtout à l'écrit ; ne pas en abuser.",
            ],
        },
    ],
})
