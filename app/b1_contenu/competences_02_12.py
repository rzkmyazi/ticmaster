# -*- coding: utf-8 -*-
"""Compétences des modules 2 à 12 — lesen, hören, schreiben, sprechen.

Chaque module reçoit quatre blocs complets :

* **Lesen** — un texte original de 200 à 300 mots, une aide lexicale et cinq
  questions corrigées et expliquées ;
* **Hören** — un dialogue transcrit, à lire à deux voix, avec quatre à cinq
  questions ; **aucun fichier audio n'est déclaré** pour ces modules, et le
  gabarit l'indique explicitement : le texte n'est jamais présenté comme un
  enregistrement ;
* **Schreiben** — une consigne avec quatre points obligatoires, un modèle
  allemand, sa traduction française, une grille sur 20 et un barème ;
* **Sprechen** — trois tâches orales avec modèles, expressions utiles et une
  grille d'auto-évaluation.

Le module 1 reste dans `competences01.py` : c'est le seul à disposer d'un vrai
fichier audio, et il sert de référence de format.

**Tout le contenu est original.** Les thèmes suivent la progression des
modules ; aucun texte de manuel n'est reproduit.
"""

#: Les quatre compétences, module par module.
COMPETENCES: dict[str, dict] = {}


# ==========================================================================
# Module 2
# ==========================================================================
COMPETENCES.update({"m02": {

"lesen": [{
 "cle": "m02-lesen-01",
 "titre_de": "Die Werkstatt im Hinterhof",
 "titre_fr": "L'atelier de la cour arrière",
 "niveau": "B1", "minutes": 14,
 "consigne_fr": ("Lisez d'abord les questions, puis le texte. Repérez les "
                 "informations demandées sans chercher à traduire chaque mot."),
 "texte": [{"titre": "Die Werkstatt im Hinterhof", "paragraphes": [
   ("Seit drei Jahren betreibt Hery eine kleine Fahrradwerkstatt in einem "
    "Hinterhof in Freiburg. „Ich habe nie eine Ausbildung als Mechaniker "
    "gemacht“, sagt er lachend. „Ich habe einfach an alten Rädern gelernt, "
    "die niemand mehr wollte.“ Heute repariert er etwa zwanzig Räder pro "
    "Woche und verkauft gebrauchte Modelle."),
   ("Sein Konzept ist ungewöhnlich: Jeder Kunde kann zuschauen und mithelfen. "
    "„Wer zuschaut, lernt, wie man eine Kette wechselt. Beim nächsten Mal "
    "versucht er es selbst.“ Hery lässt sich nicht nach Stunden bezahlen, "
    "sondern nach Aufwand. Eine kleine Reparatur kostet zwischen zehn und "
    "zwanzig Euro, die großen werden vorher besprochen."),
   ("Das Geschäft läuft gut, aber der Platz fehlt. „Ich müsste einen zweiten "
    "Raum mieten“, erklärt er. „Allerdings ist die Miete im Zentrum einfach "
    "zu hoch, deshalb bleiben wir im Hinterhof.“ Er hat sich etwas anderes "
    "überlegt: Im Sommer wird er zusätzlich Drahtesel vermieten — so heißt "
    "sein Verleih — damit Touristen leichter auf die Hügel kommen."),
   ("Wer ein Rad kaufen möchte, bekommt eine Besonderheit dazu: einen Tag "
    "Gratisreparatur nach dem Kauf. „Damit die Leute merken, dass ein Rad "
    "lange hält, wenn man es pflegt.“"),
 ]}],
 "vocabulaire_aide": [
   ["der Hinterhof", "la cour arrière"],
   ["die Werkstatt", "l'atelier"],
   ["die Kette", "la chaîne"],
   ["der Aufwand", "l'effort, le travail fourni"],
   ["mieten", "louer (un local)"],
   ["die Miete", "le loyer"],
   ["pflegen", "entretenir"],
 ],
 "questions": [
   {"q": "Hery hat eine Ausbildung als Mechaniker gemacht.",
    "type": "vrai_faux", "bonne": False,
    "explication": "FAUX. Il dit explicitement n'avoir jamais fait de formation."},
   {"q": "Wie wird Herys Arbeit bezahlt ?",
    "type": "qcm", "choix": ["Par heure", "Selon le travail effectué", "Au forfait annuel"],
    "bonne": 1,
    "explication": "« lässt sich nicht nach Stunden bezahlen, sondern nach Aufwand »."},
   {"q": "Warum bleibt die Werkstatt im Hinterhof ?",
    "type": "qcm", "choix": ["Parce que le loyer du centre est trop cher",
                             "Parce que les clients préfèrent le calme",
                             "Parce qu'il n'a pas le droit de déménager"],
    "bonne": 0,
    "explication": "« die Miete im Zentrum ist einfach zu hoch, deshalb bleiben wir im Hinterhof »."},
   {"q": "Que propose Hery en plus en été ?",
    "type": "qcm", "choix": ["Des cours de mécanique", "La location de vélos", "Un service de livraison"],
    "bonne": 1,
    "explication": "Il louera des vélos (Drahtesel) pour les touristes."},
   {"q": "Quel avantage reçoit l'acheteur d'un vélo ?",
    "type": "qcm", "choix": ["Un casque gratuit", "Un jour de réparation gratuite", "Une réduction de 20 %"],
    "bonne": 1,
    "explication": "« einen Tag Gratisreparatur nach dem Kauf »."},
 ]}],

"hoeren": [{
 "cle": "m02-hoeren-01",
 "titre_de": "Ein Reklamationsgespräch",
 "titre_fr": "Une conversation de réclamation",
 "niveau": "B1", "minutes": 12,
 "consigne_fr": ("Lisez les questions avant la lecture, puis lisez le dialogue "
                 "à voix haute avec un partenaire. Ne consultez le texte "
                 "qu'après avoir répondu."),
 "transcription": [
   ["Kundin", "Guten Tag, ich möchte dieses Gerät reklamieren."],
   ["Verkäufer", "Was ist denn damit? Sieht noch ganz neu aus."],
   ["Kundin", "Es ist neu, aber die Taste für das Display funktioniert nicht. Ich habe es vor zwei Wochen gekauft."],
   ["Verkäufer", "Haben Sie den Kassenbon?"],
   ["Kundin", "Ja, hier. Ich finde es allerdings ärgerlich, dass es sofort kaputt ist."],
   ["Verkäufer", "Das verstehe ich. Wir können es einschicken lassen — das dauert etwa drei Wochen."],
   ["Kundin", "Drei Wochen ohne Gerät ist lange. Gibt es keine Alternative?"],
   ["Verkäufer", "Wir können Ihnen ein Ersatzgerät geben, solange das andere in der Werkstatt ist."],
   ["Kundin", "Das wäre gut. Und was ist mit dem Preis?"],
   ["Verkäufer", "Der Preis bleibt gleich, Sie haben ja den vollen Betrag bezahlt. Möchten Sie das Ersatzgerät mitnehmen?"],
   ["Kundin", "Ja, gern. Vielen Dank."],
 ],
 "questions": [
   {"q": "Was funktioniert nicht ?",
    "type": "qcm", "choix": ["L'écran lui-même", "La touche de l'écran", "La batterie"],
    "bonne": 1,
    "explication": "« die Taste für das Display funktioniert nicht »."},
   {"q": "Depuis combien de temps la cliente a-t-elle l'appareil ?",
    "type": "qcm", "choix": ["Deux jours", "Deux semaines", "Deux mois"],
    "bonne": 1,
    "explication": "« Ich habe es vor zwei Wochen gekauft »."},
   {"q": "Combien de temps dure la réparation ?",
    "type": "qcm", "choix": ["Environ trois jours", "Environ trois semaines", "Environ trois mois"],
    "bonne": 1,
    "explication": "« das dauert etwa drei Wochen »."},
   {"q": "Quelle solution est proposée ?",
    "type": "qcm", "choix": ["Un remboursement", "Un appareil de remplacement", "Un bon d'achat"],
    "bonne": 1,
    "explication": "« ein Ersatzgerät geben, solange das andere in der Werkstatt ist »."},
 ]}],

"schreiben": [{
 "cle": "m02-schreiben-01",
 "titre_de": "Eine Reklamation schreiben",
 "titre_fr": "Écrire une réclamation",
 "niveau": "B1", "minutes": 30,
 "longueur": "80 à 100 mots",
 "consigne_fr": ("Écrivez un courriel de réclamation à un magasin : le produit "
                 "acheté ne fonctionne pas. Employez **une fois** le génitif et "
                 "**deux fois** une subordonnée avec weil ou dass."),
 "points_obligatoires": [
   "Le produit et la date d'achat.",
   "Le problème exactement.",
   "Ce que vous demandez (réparation, remplacement, remboursement).",
   "Un délai de réponse.",
 ],
 "modele_de": ["Sehr geehrte Damen und Herren,\n\nam zwölften Mai habe ich in Ihrem Geschäft einen Kaffeeautomaten gekauft. Leider funktioniert die Taste für die Milch seit dem ersten Tag nicht. Ich habe den Kassenbon und die Bedienungsanleitung noch.\n\nIch bitte Sie deshalb, das Gerät zu reparieren oder mir ein neues zu geben. Der Preis des Geräts war nicht gerade niedrig, daher erwarte ich eine schnelle Lösung. Bitte antworten Sie mir bis Ende dieser Woche, weil ich das Gerät täglich brauche.\n\nMit freundlichen Grüßen\nNorosoa R."],
 "modele_fr": ["Madame, Monsieur,\n\nLe douze mai, j'ai acheté une machine à café dans votre magasin. Malheureusement, la touche de la mousse de lait ne fonctionne pas depuis le premier jour. J'ai encore le ticket de caisse et le mode d'emploi.\n\nJe vous prie donc de réparer l'appareil ou de m'en donner un neuf. Le prix de l'appareil n'était pas vraiment bas, c'est pourquoi j'attends une solution rapide. Merci de me répondre avant la fin de la semaine, car j'ai besoin de l'appareil chaque jour.\n\nCordialement,\nNorosoa R."],
 "grille": [
   {"critere": "Contenu", "points": 5, "attendu": "les quatre points imposés sont présents et clairement séparés."},
   {"critere": "Structure", "points": 5, "attendu": "formule d'appel, trois paragraphes, formule de clôture et signature."},
   {"critere": "Grammaire", "points": 5, "attendu": "un génitif correct, deux subordonnées avec verbe final, verbes bien conjugués."},
   {"critere": "Vocabulaire et registre", "points": 5, "attendu": "vocabulaire commercial exact, registre formel (Sie), ton ferme mais poli."},
 ],
 "barreme_fr": ("20 points. Réussite à **12/20**. Une réclamation se juge sur la "
                "clarté des faits et de la demande : les détails concrets valent "
                "plus que les adjectifs."),
}],

"sprechen": [{
 "cle": "m02-sprechen-01",
 "titre_de": "Etwas reklamieren und aushandeln",
 "titre_fr": "Réclamer et négocier",
 "niveau": "B1", "minutes": 15,
 "consigne_fr": "Trois tâches, à faire à voix haute. Enregistrez-vous si possible.",
 "taches": [
   {"titre": "Teil 1 — Das Problem beschreiben",
    "consigne_fr": "Décrivez en 60 secondes un objet qui ne fonctionne pas : ce que c'est, quand vous l'avez acheté, ce qui ne va pas.",
    "modele_de": "Ich habe letzten Monat eine Kaffeemaschine gekauft. Am Anfang hat sie gut funktioniert, aber seit einer Woche tropft sie. Ich habe schon versucht, sie zu reinigen, aber das Problem bleibt. Ich finde das ärgerlich, weil das Gerät fast hundert Euro gekostet hat.",
    "modele_fr": "J'ai acheté une machine à café le mois dernier. Au début, elle fonctionnait bien, mais depuis une semaine elle fuit. J'ai déjà essayé de la nettoyer, mais le problème persiste. Je trouve cela agaçant, car l'appareil a coûté presque cent euros.",
    "expressions": [["seit einer Woche", "depuis une semaine"],
                    ["Ich finde das ärgerlich, weil …", "Je trouve cela agaçant, parce que …"],
                    ["Ich habe schon versucht, …", "J'ai déjà essayé de …"]]},
   {"titre": "Teil 2 — Eine Lösung vorschlagen",
    "consigne_fr": "Proposez une solution au vendeur en trois phrases : ce que vous voulez, dans quel délai, et ce qui se passe sinon.",
    "modele_de": "Ich möchte das Gerät reparieren lassen. Wenn das nicht möglich ist, hätte ich gern ein neues. Ich erwarte eine Antwort bis Freitag, sonst wende ich mich an die Verbraucherzentrale.",
    "modele_fr": "Je voudrais faire réparer l'appareil. Si ce n'est pas possible, j'aimerais en avoir un neuf. J'attends une réponse avant vendredi, sinon je m'adresserai à l'association de défense des consommateurs.",
    "expressions": [["Ich hätte gern …", "J'aimerais …"],
                    ["Wenn das nicht möglich ist, …", "Si ce n'est pas possible, …"],
                    ["sonst wende ich mich an …", "sinon je m'adresse à …"]]},
   {"titre": "Teil 3 — Aushandeln",
    "consigne_fr": "Négociez avec un partenaire : le vendeur propose une réparation en trois semaines, vous voulez une solution plus rapide.",
    "modele_de": "Verkäufer: Drei Wochen sind leider normal. — Kunde: Ich verstehe, aber ich brauche das Gerät täglich. Könnten Sie mir solange ein Ersatzgerät geben? — Verkäufer: Das ist möglich. — Kunde: Dann bin ich einverstanden.",
    "modele_fr": "Vendeur : trois semaines, c'est malheureusement normal. — Client : je comprends, mais j'ai besoin de l'appareil tous les jours. Pourriez-vous me prêter un appareil de remplacement entre-temps ? — Vendeur : c'est possible. — Client : alors je suis d'accord.",
    "expressions": [["Könnten Sie …?", "Pourriez-vous … ?"],
                    ["solange / in der Zwischenzeit", "entre-temps"],
                    ["Dann bin ich einverstanden.", "Alors je suis d'accord."]]},
 ],
 "critere_auto_evaluation": [
   "J'ai décrit le problème avec au moins trois détails concrets.",
   "J'ai proposé une solution et un délai.",
   "J'ai employé weil avec le verbe à la fin.",
   "J'ai répondu à mon partenaire au moins deux fois.",
   "J'ai tenu chaque tâche au moins 45 secondes.",
 ],
}]}})


# ==========================================================================
# Module 3
# ==========================================================================
COMPETENCES.update({"m03": {

"lesen": [{
 "cle": "m03-lesen-01",
 "titre_de": "Als die Fabrik schloss",
 "titre_fr": "Quand l'usine a fermé",
 "niveau": "B1", "minutes": 15,
 "consigne_fr": "Lisez le texte une fois, puis répondez. Le prétérit domine : repérez les verbes pour suivre la chronologie.",
 "texte": [{"titre": "Als die Fabrik schloss", "paragraphes": [
   ("1998 schloss die Textilfabrik in einer Kleinstadt in Sachsen. Fast "
    "siebenhundert Menschen verloren ihre Arbeit. Unter ihnen war Karin, "
    "damals vierundvierzig Jahre alt. „Am ersten Tag war ich erleichtert, "
    "weil ich diese Nachtschichten hasste. Am zweiten Tag hatte ich Angst“, "
    "erzählt sie."),
   ("Karin suchte achtzehn Monate lang eine Stelle. Sie schrieb über hundert "
    "Bewerbungen, doch niemand antwortete. „In meinem Alter war es "
    "schwierig“, sagt sie. „Die Firmen wollten junge Leute, die man "
    "ausbilden konnte.“ Sie machte eine Umschulung zur Altenpflegerin — "
    "damals ein Beruf mit großer Nachfrage."),
   ("Heute arbeitet sie in einem Pflegeheim in derselben Stadt. Die Arbeit "
    "ist körperlich schwer, aber sie ist zufrieden. „Ich habe etwas "
    "gefunden, das zu mir passt. Die Leute hier brauchen mich.“ Ihre Tochter "
    "ist damals in eine andere Stadt gezogen; sie kam erst fünf Jahre später "
    "zurück, mit zwei Kindern."),
   ("Auf die Frage, was sie jungen Leuten heute rät, lacht Karin. „Sich "
    "nicht auf eine einzige Firma verlassen. Eine Firma kann schließen — "
    "deine Fähigkeiten bleiben.“"),
 ]}],
 "vocabulaire_aide": [
   ["die Textilfabrik", "l'usine textile"],
   ["die Nachtschicht", "l'équipe de nuit"],
   ["die Umschulung", "la reconversion professionnelle"],
   ["die Nachfrage", "la demande"],
   ["sich verlassen auf", "compter sur"],
 ],
 "questions": [
   {"q": "Wie alt war Karin, als die Fabrik schloss ?",
    "type": "qcm", "choix": ["Vierunddreißig", "Vierundvierzig", "Vierundfünfzig"],
    "bonne": 1, "explication": "« damals vierundvierzig Jahre alt »."},
   {"q": "Was fühlte Karin am ersten Tag nach der Schließung ?",
    "type": "qcm", "choix": ["De la peur", "Du soulagement", "De la colère"],
    "bonne": 1, "explication": "« Am ersten Tag war ich erleichtert » — elle était soulagée."},
   {"q": "Wie lange suchte sie eine Stelle ?",
    "type": "qcm", "choix": ["Acht Monate", "Achtzehn Monate", "Achtzehn Jahre"],
    "bonne": 1, "explication": "« achtzehn Monate lang »."},
   {"q": "Warum wählte sie den Beruf der Altenpflegerin ?",
    "type": "qcm", "choix": ["Parce qu'il payait mieux",
                             "Parce que le métier recrutait",
                             "Parce que sa fille le lui a conseillé"],
    "bonne": 1, "explication": "« ein Beruf mit großer Nachfrage » : le métier recherchait des candidats."},
   {"q": "Quel conseil donne-t-elle aux jeunes ?",
    "type": "qcm", "choix": ["Choisir une grande entreprise",
                             "Ne pas compter sur une seule entreprise",
                             "Étudier loin de chez soi"],
    "bonne": 1, "explication": "« Sich nicht auf eine einzige Firma verlassen »."},
 ]}],

"hoeren": [{
 "cle": "m03-hoeren-01",
 "titre_de": "Gespräch über einen Umzug",
 "titre_fr": "Conversation sur un déménagement",
 "niveau": "B1", "minutes": 11,
 "consigne_fr": "Lisez le dialogue à voix haute à deux, puis répondez aux questions.",
 "transcription": [
   ["Sofia", "Du bist aber früh da."],
   ["Tobias", "Ich bin um fünf aufgestanden. Der Umzug war anstrengender, als ich dachte."],
   ["Sofia", "Wo wohnst du jetzt genau?"],
   ["Tobias", "In der Nähe vom Bahnhof, drei Stationen mit der Straßenbahn. Vorher brauchte ich eine Stunde zur Arbeit, jetzt sind es zwanzig Minuten."],
   ["Sofia", "Das klingt gut. Und die Wohnung?"],
   ["Tobias", "Kleiner, aber heller. Und billiger — die alte Miete war einfach zu hoch."],
   ["Sofia", "Hast du schon alles ausgepackt?"],
   ["Tobias", "Nein. Ich habe gestern nur die Küche eingerichtet. Danach war ich so müde, dass ich sofort eingeschlafen bin."],
   ["Sofia", "Brauchst du Hilfe am Wochenende?"],
   ["Tobias", "Gern. Am Samstag ab zehn?"],
 ],
 "questions": [
   {"q": "Pourquoi Tobias est-il arrivé tôt ?",
    "type": "qcm", "choix": ["Il habite plus près", "Il s'est levé à cinq heures", "Il a pris un taxi"],
    "bonne": 1, "explication": "« Ich bin um fünf aufgestanden »."},
   {"q": "Combien de temps met-il pour aller au travail ?",
    "type": "qcm", "choix": ["Une heure", "Trois stations de tram", "Vingt minutes"],
    "bonne": 2, "explication": "« jetzt sind es zwanzig Minuten » ; les trois stations concernent le trajet jusqu'à la gare."},
   {"q": "Comment est le nouvel appartement ?",
    "type": "qcm", "choix": ["Plus grand et plus clair", "Plus petit mais plus clair et moins cher", "Plus cher mais plus grand"],
    "bonne": 1, "explication": "« Kleiner, aber heller. Und billiger »."},
   {"q": "Qu'a-t-il déjà déballé ?",
    "type": "qcm", "choix": ["La chambre", "La cuisine", "Le salon"],
    "bonne": 1, "explication": "« Ich habe gestern nur die Küche eingerichtet »."},
 ]}],

"schreiben": [{
 "cle": "m03-schreiben-01",
 "titre_de": "Eine Veränderung in meinem Leben",
 "titre_fr": "Un changement dans ma vie",
 "niveau": "B1", "minutes": 30,
 "longueur": "80 à 100 mots",
 "consigne_fr": ("Racontez un changement dans votre vie. Employez **le prétérit** "
                 "au moins quatre fois, un **plus-que-parfait** et une "
                 "subordonnée avec als."),
 "points_obligatoires": [
   "Ce qui a changé et quand.",
   "Comment vous vous sentiez avant.",
   "Comment vous vous sentez maintenant.",
   "Ce que vous en avez appris.",
 ],
 "modele_de": ["Vor drei Jahren wechselte ich die Schule. Damals war ich fünfzehn und hatte Angst vor dieser Entscheidung. Ich hatte alle meine Freunde an der alten Schule gelassen und kannte niemanden in der neuen Klasse.\n\nDie ersten Wochen waren schwierig. Ich sprach wenig und ging sofort nach Hause. Als ich aber einem Mitschüler bei den Hausaufgaben half, änderte sich alles: Wir wurden Freunde.\n\nHeute bin ich froh, dass ich gewechselt habe. Ich habe gelernt, dass man neue Situationen nicht vermeiden soll, sondern Schritt für Schritt angehen muss."],
 "modele_fr": ["Il y a trois ans, j'ai changé d'école. À l'époque, j'avais quinze ans et j'avais peur de cette décision. J'avais laissé tous mes amis dans l'ancienne école et je ne connaissais personne dans la nouvelle classe.\n\nLes premières semaines ont été difficiles. Je parlais peu et je rentrais tout de suite à la maison. Mais quand j'ai aidé un camarade à faire ses devoirs, tout a changé : nous sommes devenus amis.\n\nAujourd'hui, je suis content d'avoir changé. J'ai appris qu'il ne faut pas fuir les situations nouvelles, mais les aborder pas à pas."],
 "grille": [
   {"critere": "Contenu", "points": 5, "attendu": "les quatre points imposés, avec des faits concrets plutôt que des généralités."},
   {"critere": "Structure", "points": 5, "attendu": "chronologie lisible : avant, pendant, aujourd'hui."},
   {"critere": "Grammaire", "points": 5, "attendu": "prétérit correct (fort et faible), un plus-que-parfait, als avec le verbe à la fin."},
   {"critere": "Vocabulaire", "points": 5, "attendu": "vocabulaire du changement et des émotions, connecteurs temporels."},
 ],
 "barreme_fr": "20 points. Réussite à **12/20**. Le récit doit rester au passé jusqu'au dernier paragraphe : ne pas revenir au présent au milieu.",
}],

"sprechen": [{
 "cle": "m03-sprechen-01",
 "titre_de": "Über Veränderungen erzählen",
 "titre_fr": "Raconter des changements",
 "niveau": "B1", "minutes": 15,
 "consigne_fr": "Trois tâches orales, à voix haute, avec un chronomètre.",
 "taches": [
   {"titre": "Teil 1 — Erzählen Sie von einem Umzug oder Wechsel",
    "consigne_fr": "Racontez en 90 secondes un changement que vous avez vécu : quand, pourquoi, comment vous vous sentiez.",
    "modele_de": "Vor zwei Jahren bin ich in eine andere Stadt gezogen. Ich hatte dort eine Stelle gefunden, aber ich kannte niemanden. Am Anfang fühlte ich mich allein, besonders am Wochenende. Nach drei Monaten habe ich einen Sprachkurs besucht, und dort habe ich Freunde gefunden.",
    "modele_fr": "Il y a deux ans, j'ai déménagé dans une autre ville. J'y avais trouvé un poste, mais je ne connaissais personne. Au début, je me sentais seul, surtout le week-end. Au bout de trois mois, j'ai suivi un cours de langue, et là j'ai trouvé des amis.",
    "expressions": [["Vor zwei Jahren bin ich … gezogen", "Il y a deux ans, j'ai déménagé à …"],
                    ["Am Anfang fühlte ich mich …", "Au début, je me sentais …"],
                    ["Nach drei Monaten …", "Au bout de trois mois …"]]},
   {"titre": "Teil 2 — Vergleichen Sie früher und heute",
    "consigne_fr": "Comparez votre vie d'avant et d'aujourd'hui en quatre phrases avec früher et heute.",
    "modele_de": "Früher habe ich jeden Abend ferngesehen, heute lese ich lieber. Früher wohnte ich bei meinen Eltern, heute habe ich eine kleine Wohnung. Damals hatte ich mehr Freizeit, aber weniger Geld.",
    "modele_fr": "Avant, je regardais la télévision chaque soir ; aujourd'hui, je préfère lire. Avant, j'habitais chez mes parents ; aujourd'hui, j'ai un petit appartement. À l'époque, j'avais plus de temps libre, mais moins d'argent.",
    "expressions": [["Früher … heute …", "Avant … aujourd'hui …"],
                    ["Damals hatte ich …", "À l'époque, j'avais …"],
                    ["weniger / mehr", "moins / plus"]]},
   {"titre": "Teil 3 — Über Glück sprechen",
    "consigne_fr": "Répondez à la question : Was bedeutet Glück für Sie? Argumentez en deux phrases avec un exemple.",
    "modele_de": "Für mich bedeutet Glück nicht Reichtum, sondern Zeit. Ich bin glücklich, wenn ich mit meiner Familie essen kann. Glück haben und glücklich sein sind für mich zwei verschiedene Dinge.",
    "modele_fr": "Pour moi, le bonheur n'est pas la richesse, mais le temps. Je suis heureux quand je peux manger avec ma famille. Avoir de la chance et être heureux sont deux choses différentes pour moi.",
    "expressions": [["Für mich bedeutet Glück …", "Pour moi, le bonheur signifie …"],
                    ["nicht …, sondern …", "non pas …, mais …"],
                    ["Ich bin glücklich, wenn …", "Je suis heureux quand …"]]},
 ],
 "critere_auto_evaluation": [
   "J'ai raconté au prétérit et non au parfait.",
   "J'ai donné au moins une date ou une durée précise.",
   "J'ai exprimé deux émotions différentes.",
   "J'ai comparé le passé et le présent.",
   "J'ai parlé 90 secondes sans interruption.",
 ],
}]}})


# ==========================================================================
# Module 4
# ==========================================================================
COMPETENCES.update({"m04": {

"lesen": [{
 "cle": "m04-lesen-01",
 "titre_de": "Die Bewerbung, die alles änderte",
 "titre_fr": "La candidature qui a tout changé",
 "niveau": "B1", "minutes": 16,
 "consigne_fr": "Lisez le texte en trois minutes, puis répondez sans revenir au texte plus de deux fois.",
 "texte": [{"titre": "Die Bewerbung, die alles änderte", "paragraphes": [
   ("Faly hatte einen guten Job in der Buchhaltung, aber er war unzufrieden. "
    "„Ich habe jeden Morgen auf die Uhr geschaut und gehofft, dass es schon "
    "Freitag ist“, erzählt er. Acht Jahre lang hatte er dieselben Aufgaben "
    "erledigt, und er wusste, dass er so weitermachen könnte, bis er in "
    "Rente geht."),
   ("Eines Abends sah er eine Anzeige: Ein kleines Unternehmen suchte einen "
    "Mitarbeiter für die Kundenbetreuung. Das Gehalt war niedriger, die "
    "Stelle unsicherer — und trotzdem bewarb er sich. „Wenn ich es nicht "
    "versuche, würde ich es mein Leben lang bereuen“, dachte er."),
   ("Im Vorstellungsgespräch fragte ihn die Chefin, warum er wechseln wolle. "
    "Faly antwortete ehrlich: „Ich brauche eine Aufgabe, bei der ich mit "
    "Menschen zu tun habe. Zahlen sind wichtig, aber sie antworten nicht.“ "
    "Die Chefin lachte — und stellte ihn ein."),
   ("Zwei Jahre später leitet Faly das Kundenteam. „Manchmal ist der Druck "
    "höher als früher“, sagt er. „Aber ich zähle nicht mehr die Tage bis "
    "Freitag. Ich hätte das viel früher machen sollen.“"),
 ]}],
 "vocabulaire_aide": [
   ["die Buchhaltung", "la comptabilité"],
   ["die Anzeige", "l'annonce"],
   ["bereuen", "regretter"],
   ["das Vorstellungsgespräch", "l'entretien d'embauche"],
   ["ehrlich", "honnête, franchement"],
   ["der Druck", "la pression"],
 ],
 "questions": [
   {"q": "Pourquoi Faly était-il insatisfait ?",
    "type": "qcm", "choix": ["Son salaire était trop bas", "Il avait les mêmes tâches depuis huit ans", "Son chef était méchant"],
    "bonne": 1, "explication": "« Acht Jahre lang hatte er dieselben Aufgaben erledigt »."},
   {"q": "Le nouveau poste offrait de meilleures conditions financières.",
    "type": "vrai_faux", "bonne": False,
    "explication": "FAUX : « Das Gehalt war niedriger, die Stelle unsicherer »."},
   {"q": "Comment a-t-il justifié son changement en entretien ?",
    "type": "qcm", "choix": ["Il voulait plus d'argent", "Il voulait un contact avec les gens", "Il voulait moins d'heures"],
    "bonne": 1, "explication": "« Ich brauche eine Aufgabe, bei der ich mit Menschen zu tun habe »."},
   {"q": "Que fait-il aujourd'hui ?",
    "type": "qcm", "choix": ["Il est retourné à la comptabilité", "Il dirige l'équipe clients", "Il a créé son entreprise"],
    "bonne": 1, "explication": "« Zwei Jahre später leitet Faly das Kundenteam »."},
   {"q": "Quel regret exprime-t-il à la fin ?",
    "type": "qcm", "choix": ["D'avoir changé de métier", "De ne pas l'avoir fait plus tôt", "D'avoir demandé un salaire trop élevé"],
    "bonne": 1, "explication": "« Ich hätte das viel früher machen sollen » — reproche au passé, au subjonctif II."},
 ]}],

"hoeren": [{
 "cle": "m04-hoeren-01",
 "titre_de": "Ein Vorstellungsgespräch",
 "titre_fr": "Un entretien d'embauche",
 "niveau": "B1", "minutes": 13,
 "consigne_fr": "Lisez le dialogue à deux, à voix haute. Répondez ensuite aux questions.",
 "transcription": [
   ["Chefin", "Guten Tag, Herr Rakoto. Setzen Sie sich bitte. Warum haben Sie sich bei uns beworben?"],
   ["Bewerber", "Ihre Anzeige hat mich angesprochen, weil Sie mit kleinen Teams arbeiten. Ich habe Erfahrung in der Kundenbetreuung und möchte mehr Verantwortung übernehmen."],
   ["Chefin", "Was machen Sie, wenn ein Kunde unzufrieden ist?"],
   ["Bewerber", "Zuerst höre ich zu und frage nach, was genau nicht geklappt hat. Dann schlage ich eine Lösung vor. Wenn ich nicht helfen kann, gebe ich das ehrlich zu und suche mit dem Kunden eine Alternative."],
   ["Chefin", "Und warum sollten wir Sie einstellen?"],
   ["Bewerber", "Weil ich zuverlässig bin und weil ich gerne lerne. In meinem letzten Job habe ich ein neues System eingeführt."],
   ["Chefin", "Haben Sie Fragen an uns?"],
   ["Bewerber", "Ja. Wie sieht die Einarbeitung aus, und wann könnte ich anfangen?"],
   ["Chefin", "Wir melden uns bis Ende der Woche."],
 ],
 "questions": [
   {"q": "Pourquoi le candidat a-t-il postulé ?",
    "type": "qcm", "choix": ["Le salaire est élevé", "L'entreprise travaille en petites équipes", "Le poste est proche de chez lui"],
    "bonne": 1, "explication": "« weil Sie mit kleinen Teams arbeiten »."},
   {"q": "Que fait-il face à un client mécontent ?",
    "type": "qcm", "choix": ["Il appelle son chef", "Il écoute puis propose une solution", "Il propose un remboursement immédiat"],
    "bonne": 1, "explication": "« Zuerst höre ich zu » puis « Dann schlage ich eine Lösung vor »."},
   {"q": "Quels sont ses deux atouts selon lui ?",
    "type": "qcm", "choix": ["L'expérience et les langues", "La fiabilité et l'envie d'apprendre", "La rapidité et la patience"],
    "bonne": 1, "explication": "« weil ich zuverlässig bin und weil ich gerne lerne »."},
   {"q": "Quand aura-t-il une réponse ?",
    "type": "qcm", "choix": ["Aujourd'hui", "Avant la fin de la semaine", "Dans un mois"],
    "bonne": 1, "explication": "« Wir melden uns bis Ende der Woche »."},
 ]}],

"schreiben": [{
 "cle": "m04-schreiben-01",
 "titre_de": "Bewerbung um ein Praktikum",
 "titre_fr": "Candidature pour un stage",
 "niveau": "B1", "minutes": 35,
 "longueur": "90 à 110 mots",
 "consigne_fr": ("Écrivez une lettre de motivation pour un stage. Employez "
                 "**deux subordonnées** avec weil, **un subjonctif II** "
                 "(würde, hätte ou könnte) et les formes polies de salutation."),
 "points_obligatoires": [
   "Le stage visé et pourquoi cette entreprise.",
   "Vos compétences et une expérience concrète.",
   "Ce que vous souhaitez apprendre.",
   "Votre disponibilité.",
 ],
 "modele_de": ["Sehr geehrte Frau Berger,\n\nmit großem Interesse habe ich Ihre Anzeige für ein Praktikum im Bereich Marketing gelesen. Ich bewerbe mich um diese Stelle, weil Ihr Unternehmen in meiner Stadt bekannt ist und weil ich die Arbeit mit sozialen Medien sehr schätze.\n\nZurzeit studiere ich Betriebswirtschaft im dritten Semester. Letztes Jahr habe ich für einen kleinen Verein eine Kampagne organisiert — ich könnte Ihnen gern Beispiele zeigen. Am liebsten würde ich lernen, wie man Inhalte für ein größeres Publikum plant.\n\nIch wäre ab Anfang Juli verfügbar. Über eine Antwort würde ich mich sehr freuen.\n\nMit freundlichen Grüßen\nMiora Rabe"],
 "modele_fr": ["Madame Berger,\n\nC'est avec un grand intérêt que j'ai lu votre annonce de stage dans le domaine du marketing. Je postule pour ce poste, parce que votre entreprise est connue dans ma ville et parce que j'apprécie beaucoup le travail avec les réseaux sociaux.\n\nActuellement, j'étudie la gestion en troisième semestre. L'année dernière, j'ai organisé une campagne pour une petite association — je pourrais volontiers vous en montrer des exemples. J'aimerais surtout apprendre comment on planifie des contenus pour un public plus large.\n\nJe serais disponible à partir du début juillet. Je me réjouirais beaucoup d'une réponse.\n\nCordialement,\nMiora Rabe"],
 "grille": [
   {"critere": "Contenu", "points": 5, "attendu": "les quatre points imposés, dont une expérience concrète et vérifiable."},
   {"critere": "Structure", "points": 5, "attendu": "adresse, objet implicite, trois paragraphes, disponibilité, clôture."},
   {"critere": "Grammaire", "points": 5, "attendu": "deux subordonnées avec weil, un subjonctif II de politesse, verbes corrects."},
   {"critere": "Registre", "points": 5, "attendu": "vouvoiement cohérent, ton confiant sans exagération, formule de clôture exacte."},
 ],
 "barreme_fr": "20 points. Réussite à **12/20**. Une candidature sans exemple concret perd toujours des points de contenu.",
}],

"sprechen": [{
 "cle": "m04-sprechen-01",
 "titre_de": "Sich bewerben und vorstellen",
 "titre_fr": "Postuler et se présenter",
 "niveau": "B1", "minutes": 18,
 "consigne_fr": "Trois tâches à faire à voix haute, enregistrées si possible.",
 "taches": [
   {"titre": "Teil 1 — Kurze Selbstvorstellung im Gespräch",
    "consigne_fr": "Présentez-vous comme en entretien : formation, expérience, point fort. 60 secondes.",
    "modele_de": "Ich heiße Faly und komme aus Antananarivo. Ich habe Informatik studiert und arbeite seit zwei Jahren als Entwickler. Mein größter Vorteil ist, dass ich geduldig Probleme analysiere, bevor ich eine Lösung vorschlage.",
    "modele_fr": "Je m'appelle Faly et je viens d'Antananarivo. J'ai étudié l'informatique et je travaille depuis deux ans comme développeur. Mon plus grand atout est d'analyser patiemment les problèmes avant de proposer une solution.",
    "expressions": [["Ich habe … studiert", "J'ai étudié …"],
                    ["seit zwei Jahren", "depuis deux ans"],
                    ["Mein größter Vorteil ist, dass …", "Mon plus grand atout est que …"]]},
   {"titre": "Teil 2 — Auf eine schwierige Frage reagieren",
    "consigne_fr": "On vous demande : Was ist Ihre größte Schwäche? Répondez honnêtement, puis retournez la faiblesse en progrès.",
    "modele_de": "Ich arbeite manchmal zu genau und brauche dadurch mehr Zeit. Ich habe aber gelernt, Prioritäten zu setzen: Erst mache ich das Wichtigste fertig, dann die Details.",
    "modele_fr": "Je travaille parfois trop précisément et j'ai donc besoin de plus de temps. Mais j'ai appris à fixer des priorités : d'abord je termine l'essentiel, ensuite les détails.",
    "expressions": [["Ich arbeite manchmal zu …", "Je travaille parfois trop …"],
                    ["Ich habe aber gelernt, …", "Mais j'ai appris à …"],
                    ["Erst …, dann …", "D'abord …, ensuite …"]]},
   {"titre": "Teil 3 — Fragen an den Arbeitgeber stellen",
    "consigne_fr": "Posez trois questions pertinentes à la fin d'un entretien, avec des formules polies.",
    "modele_de": "Könnten Sie mir etwas über die Einarbeitung erzählen? Wie groß ist das Team, mit dem ich arbeiten würde? Und wann könnte ich anfangen?",
    "modele_fr": "Pourriez-vous m'en dire plus sur l'intégration ? Quelle est la taille de l'équipe avec laquelle je travaillerais ? Et quand pourrais-je commencer ?",
    "expressions": [["Könnten Sie mir … erzählen?", "Pourriez-vous me raconter … ?"],
                    ["Wie groß ist …?", "Quelle est la taille de … ?"],
                    ["wann könnte ich anfangen?", "quand pourrais-je commencer ?"]]},
 ],
 "critere_auto_evaluation": [
   "Je me suis présenté sans lire mes notes.",
   "J'ai donné une expérience concrète avec une durée.",
   "J'ai employé au moins une fois könnte ou würde.",
   "J'ai posé au moins deux questions à l'employeur.",
   "J'ai regardé mon interlocuteur plutôt que mes notes.",
 ],
}]}})


# ==========================================================================
# Module 5
# ==========================================================================
COMPETENCES.update({"m05": {

"lesen": [{
 "cle": "m05-lesen-01",
 "titre_de": "Ein Dorf ohne Autos",
 "titre_fr": "Un village sans voitures",
 "niveau": "B1", "minutes": 15,
 "consigne_fr": "Lisez le texte, puis répondez aux cinq questions.",
 "texte": [{"titre": "Ein Dorf ohne Autos", "paragraphes": [
   ("Im Dorf Sagerode in Niedersachsen fahren seit fünf Jahren keine "
    "Privatwagen mehr durch den Ortskern. Die Gemeinde hat die Hauptstraße "
    "gesperrt und einen Parkplatz am Rand gebaut. „Am Anfang waren viele "
    "wütend“, sagt Bürgermeisterin Anke Rohlfing. „Heute wollen fast alle "
    "nicht mehr zurück.“"),
   ("Die Idee entstand aus einem Problem: Der Verkehr war so stark, dass "
    "Kinder nicht allein zur Schule gehen konnten. Zwei Jahre lang wurde "
    "diskutiert, dann entschied der Gemeinderat mit knapper Mehrheit. "
    "Dreißig Prozent der Haushalte besitzen noch ein Auto, aber sie parken "
    "außerhalb."),
   ("Statt Autos gibt es jetzt einen kleinen Elektrobus, der alle zwei "
    "Stunden fährt, und einen Lastenradverleih für Einkäufe. „Der Bus ist "
    "nicht perfekt“, gibt Frau Rohlfing zu. „Wer nachts krank wird, braucht "
    "ein Taxi. Aber die Zahl der Unfälle mit Kindern ist seitdem um zwei "
    "Drittel gesunken.“"),
   ("Die Kosten waren überschaubar: Der Parkplatz kostete weniger als eine "
    "Umgehungsstraße, die früher im Gespräch war. „Wir haben mit kleinem "
    "Geld angefangen, und nach und nach ist daraus ein Konzept geworden“, "
    "sagt die Bürgermeisterin."),
 ]}],
 "vocabulaire_aide": [
   ["der Ortskern", "le centre du village"],
   ["sperren", "fermer (une rue)"],
   ["die Mehrheit", "la majorité"],
   ["die Umgehungsstraße", "la rocade"],
   ["überschaubar", "raisonnable, maîtrisable"],
   ["sinken", "baisser"],
 ],
 "questions": [
   {"q": "Quelle décision la commune a-t-elle prise ?",
    "type": "qcm", "choix": ["Interdire les voitures privées dans le centre", "Construire une rocade", "Taxer les automobilistes"],
    "bonne": 0, "explication": "« fahren seit fünf Jahren keine Privatwagen mehr durch den Ortskern »."},
   {"q": "Quel problème a déclenché le débat ?",
    "type": "qcm", "choix": ["Le bruit", "La sécurité des enfants", "Le manque de parkings"],
    "bonne": 1, "explication": "« Der Verkehr war so stark, dass Kinder nicht allein zur Schule gehen konnten »."},
   {"q": "Combien de foyers possèdent encore une voiture ?",
    "type": "qcm", "choix": ["Aucun", "Trois pour cent", "Trente pour cent"],
    "bonne": 2, "explication": "« Dreißig Prozent der Haushalte besitzen noch ein Auto »."},
   {"q": "Quelle critique la maire admet-elle ?",
    "type": "qcm", "choix": ["Le bus ne circule pas la nuit", "Le bus est trop cher", "Le village est isolé"],
    "bonne": 0, "explication": "« Wer nachts krank wird, braucht ein Taxi » : le bus ne roule que toutes les deux heures."},
   {"q": "Pourquoi le projet a-t-il été accepté ?",
    "type": "qcm", "choix": ["Parce qu'il coûtait moins cher qu'une rocade", "Parce que l'État l'a financé", "Parce que la majorité n'avait pas de voiture"],
    "bonne": 0, "explication": "« Der Parkplatz kostete weniger als eine Umgehungsstraße »."},
 ]}],

"hoeren": [{
 "cle": "m05-hoeren-01",
 "titre_de": "Eine Diskussion über Mülltrennung",
 "titre_fr": "Une discussion sur le tri des déchets",
 "niveau": "B1", "minutes": 12,
 "consigne_fr": "Lisez le dialogue à deux voix, puis répondez.",
 "transcription": [
   ["Lala", "Sag mal, trennst du wirklich deinen Müll?"],
   ["Hery", "Ja, seit einem Jahr. Am Anfang war es kompliziert, weil es hier vier Tonnen gibt."],
   ["Lala", "Vier? Bei uns sind es nur zwei."],
   ["Hery", "Papier, Verpackung, Bio und Restmüll. Der Bio-Eimer ist der schwierigste, weil alles schnell riecht."],
   ["Lala", "Und lohnt sich das wirklich?"],
   ["Hery", "Ich glaube schon. Aber ich muss zugeben: Die Verpackungen sind das Problem. Manche Kartons sind beschichtet, die kann man nicht recyceln."],
   ["Lala", "Deshalb kaufe ich lieber unverpackt."],
   ["Hery", "Das ist besser, aber teurer. Ich versuche, beides zu machen: weniger kaufen und besser trennen."],
 ],
 "questions": [
   {"q": "Depuis combien de temps Hery trie-t-il ses déchets ?",
    "type": "qcm", "choix": ["Un mois", "Un an", "Quatre ans"],
    "bonne": 1, "explication": "« seit einem Jahr »."},
   {"q": "Pourquoi le tri est-il compliqué chez Hery ?",
    "type": "qcm", "choix": ["Il y a quatre poubelles", "Il n'a pas de place", "Les voisins ne trient pas"],
    "bonne": 0, "explication": "« weil es hier vier Tonnen gibt »."},
   {"q": "Quel est le problème des emballages ?",
    "type": "qcm", "choix": ["Ils sont trop lourds", "Certains cartons sont enduits (beschichtet)", "Ils coûtent trop cher"],
    "bonne": 1, "explication": "« beschichtet » : enduit, ce qui empêche le recyclage."},
   {"q": "Quelle solution Lala préfère-t-elle ?",
    "type": "qcm", "choix": ["Acheter sans emballage", "Tout jeter au même endroit", "Composter chez soi"],
    "bonne": 0, "explication": "« Deshalb kaufe ich lieber unverpackt »."},
 ]}],

"schreiben": [{
 "cle": "m05-schreiben-01",
 "titre_de": "Ein Leserbrief zum Umweltschutz",
 "titre_fr": "Un courrier des lecteurs sur l'environnement",
 "niveau": "B1", "minutes": 30,
 "longueur": "80 à 100 mots",
 "consigne_fr": ("Écrivez un courrier des lecteurs sur une mesure "
                 "environnementale de votre ville. Employez **damit** ou "
                 "**um … zu** au moins une fois, et **un comparatif**."),
 "points_obligatoires": [
   "La mesure et ce que vous en pensez.",
   "Un argument pour.",
   "Une critique ou une limite.",
   "Une proposition concrète.",
 ],
 "modele_de": ["Zum Artikel über die neuen Fahrradwege möchte ich kurz Stellung nehmen.\n\nIch finde die Idee grundsätzlich gut, weil mehr Radfahrer weniger Staus bedeuten. In meiner Straße gibt es allerdings einen Nachteil: Der neue Weg ist schmaler als der alte, und die Kinder können nicht mehr nebeneinander fahren.\n\nIch würde vorschlagen, dass die Stadt zuerst die Schulwege verbessert, damit die Kinder sicherer unterwegs sind. Sonst verlieren wir das Vertrauen der Familien.\n\nMit freundlichen Grüßen\nTahina R."],
 "modele_fr": ["Je souhaite réagir brièvement à l'article sur les nouvelles pistes cyclables.\n\nJe trouve l'idée globalement bonne, car plus de cyclistes signifie moins d'embouteillages. Dans ma rue, il y a toutefois un inconvénient : la nouvelle piste est plus étroite que l'ancienne, et les enfants ne peuvent plus rouler côte à côte.\n\nJe proposerais que la ville améliore d'abord les itinéraires scolaires, afin que les enfants soient plus en sécurité. Sinon, nous perdons la confiance des familles.\n\nCordialement,\nTahina R."],
 "grille": [
   {"critere": "Contenu", "points": 5, "attendu": "les quatre points imposés ; l'argument et la critique ne se contredisent pas."},
   {"critere": "Structure", "points": 5, "attendu": "une introduction qui situe l'article, un développement, une proposition finale."},
   {"critere": "Grammaire", "points": 5, "attendu": "damit ou um … zu correct, un comparatif avec als, dass avec verbe final."},
   {"critere": "Style", "points": 5, "attendu": "registre neutre et argumenté, pas d'invective ; vocabulaire de l'environnement."},
 ],
 "barreme_fr": "20 points. Réussite à **12/20**. Un courrier des lecteurs critique une mesure, pas une personne : le ton compte.",
}],

"sprechen": [{
 "cle": "m05-sprechen-01",
 "titre_de": "Umwelt: diskutieren und präsentieren",
 "titre_fr": "Environnement : discuter et présenter",
 "niveau": "B1", "minutes": 18,
 "consigne_fr": "Trois tâches orales, chronométrées.",
 "taches": [
   {"titre": "Teil 1 — Meinung äußern",
    "consigne_fr": "Donnez votre avis sur cette phrase : « Jeder soll weniger Auto fahren. » Deux arguments, un exemple.",
    "modele_de": "Ich stimme teilweise zu. Einerseits ist es richtig, dass Autos viel CO2 produzieren. Andererseits wohnen viele Leute auf dem Land, wo es keinen Bus gibt. In meiner Stadt fahren die Busse zum Beispiel nur bis acht Uhr abends. Deshalb finde ich: Erst muss der Nahverkehr besser werden, dann können die Leute umsteigen.",
    "modele_fr": "Je suis partiellement d'accord. D'un côté, il est vrai que les voitures produisent beaucoup de CO2. De l'autre, beaucoup de gens vivent à la campagne, où il n'y a pas de bus. Dans ma ville, par exemple, les bus ne circulent que jusqu'à huit heures du soir. C'est pourquoi je pense : d'abord il faut améliorer les transports publics, ensuite les gens pourront changer.",
    "expressions": [["Einerseits … andererseits …", "D'un côté … de l'autre …"],
                    ["Ich stimme teilweise zu.", "Je suis partiellement d'accord."],
                    ["Deshalb finde ich: Erst …, dann …", "C'est pourquoi je pense : d'abord …, ensuite …"]]},
   {"titre": "Teil 2 — Ein Projekt vorstellen",
    "consigne_fr": "Présentez en 90 secondes un projet écologique réalisable dans votre quartier : objectif, étapes, coût.",
    "modele_de": "Mein Projekt heißt „Ein Baum pro Haus“. Ziel ist es, dass jede Straße mehr Schatten hat. Zuerst sprechen wir mit der Gemeinde, dann sammeln wir Geld bei den Nachbarn. Ein Baum kostet etwa achtzig Euro, und in einem Jahr könnten wir zwanzig Bäume pflanzen. Damit die Bäume überleben, brauchen wir freiwillige Helfer, die sie im Sommer gießen.",
    "modele_fr": "Mon projet s'appelle « Un arbre par maison ». L'objectif est que chaque rue ait plus d'ombre. D'abord nous parlons à la municipalité, ensuite nous collectons de l'argent chez les voisins. Un arbre coûte environ quatre-vingts euros, et en un an nous pourrions en planter vingt. Pour que les arbres survivent, nous avons besoin de bénévoles qui les arrosent en été.",
    "expressions": [["Mein Projekt heißt …", "Mon projet s'appelle …"],
                    ["Ziel ist es, dass …", "L'objectif est que …"],
                    ["Zuerst …, dann …", "D'abord …, ensuite …"],
                    ["Damit … brauchen wir …", "Pour que …, nous avons besoin de …"]]},
   {"titre": "Teil 3 — Mit dem Partner verhandeln",
    "consigne_fr": "Votre partenaire veut acheter une voiture, vous préférez un vélo cargo. Négociez quatre échanges.",
    "modele_de": "Partner: Mit Kindern brauchen wir ein Auto. — Sie: Ich verstehe das, aber ein Lastenrad ist billiger als ein zweites Auto. — Partner: Und im Winter? — Sie: Im Winter könnten wir Carsharing nutzen. Wollen wir die Kosten vergleichen?",
    "modele_fr": "Partenaire : avec des enfants, nous avons besoin d'une voiture. — Vous : je comprends, mais un vélo cargo coûte moins cher qu'une deuxième voiture. — Partenaire : et en hiver ? — Vous : en hiver, nous pourrions utiliser l'autopartage. Comparons les coûts ?",
    "expressions": [["Ich verstehe das, aber …", "Je comprends, mais …"],
                    ["billiger als", "moins cher que"],
                    ["Wollen wir … vergleichen?", "Comparons-nous … ?"]]},
 ],
 "critere_auto_evaluation": [
   "J'ai donné deux arguments opposés sans me contredire.",
   "J'ai employé au moins un comparatif avec als.",
   "J'ai utilisé damit ou um … zu correctement.",
   "J'ai proposé une solution concrète et chiffrée.",
   "J'ai réagi au moins trois fois à mon partenaire.",
 ],
}]}})


# ==========================================================================
# Module 6
# ==========================================================================
COMPETENCES.update({"m06": {

"lesen": [{
 "cle": "m06-lesen-01",
 "titre_de": "Der Brief, der nie kam",
 "titre_fr": "La lettre qui n'est jamais arrivée",
 "niveau": "B1", "minutes": 15,
 "consigne_fr": "Lisez le texte, puis répondez. Attention aux pronoms relatifs : ils désignent toujours le nom qui les précède.",
 "texte": [{"titre": "Der Brief, der nie kam", "paragraphes": [
   ("Naina arbeitet seit vier Jahren bei einer Versicherung, deren Büro im "
    "Zentrum liegt. Jeden Tag beantwortet sie Briefe von Kunden, die mit "
    "einer Entscheidung nicht einverstanden sind. „Am Anfang habe ich mich "
    "sehr geärgert“, erzählt sie. „Heute kann ich besser unterscheiden "
    "zwischen dem, was meine Aufgabe ist, und dem, was die Firma falsch "
    "gemacht hat.“"),
   ("Vor zwei Jahren schrieb sie einen Brief, den sie nie abschickte. Darin "
    "stand alles, was sie über ihren Chef dachte. „Ich habe den Brief in die "
    "Schublade gelegt und eine Woche gewartet. Danach habe ich ihn "
    "gelöscht.“ Statt eines Briefes bat sie um ein Gespräch — und bekam "
    "einen neuen Aufgabenbereich, der ihr mehr lag."),
   ("Heute leitet Naina ein kleines Team. Sie sagt: „Ich achte darauf, dass "
    "niemand hier das Gefühl hat, unsichtbar zu sein. Das ist das Problem, "
    "das mich früher am meisten gestört hat.“"),
 ]}],
 "vocabulaire_aide": [
   ["die Versicherung", "l'assurance"],
   ["einverstanden sein mit", "être d'accord avec"],
   ["sich ärgern über", "s'énerver de"],
   ["der Aufgabenbereich", "le domaine de responsabilité"],
   ["unsichtbar", "invisible"],
 ],
 "questions": [
   {"q": "Depuis combien de temps Naina travaille-t-elle dans cette assurance ?",
    "type": "qcm", "choix": ["Deux ans", "Quatre ans", "Dix ans"],
    "bonne": 1, "explication": "« seit vier Jahren »."},
   {"q": "Que faisait-elle autrefois face aux réclamations ?",
    "type": "qcm", "choix": ["Elle s'énervait beaucoup", "Elle ne répondait pas", "Elle transmettait tout à son chef"],
    "bonne": 0, "explication": "« Am Anfang habe ich mich sehr geärgert »."},
   {"q": "Qu'est devenue la lettre qu'elle avait écrite ?",
    "type": "qcm", "choix": ["Elle l'a envoyée", "Elle l'a supprimée", "Elle l'a donnée à un collègue"],
    "bonne": 1, "explication": "« Danach habe ich ihn gelöscht »."},
   {"q": "Qu'a-t-elle obtenu à la place ?",
    "type": "qcm", "choix": ["Un poste dans un autre bureau", "Un domaine de tâches qui lui convenait mieux", "Une augmentation"],
    "bonne": 1, "explication": "« einen neuen Aufgabenbereich, der ihr mehr lag »."},
   {"q": "Que veut-elle éviter pour son équipe ?",
    "type": "qcm", "choix": ["Les réunions trop longues", "Le sentiment d'être invisible", "Les horaires flexibles"],
    "bonne": 1, "explication": "« dass niemand hier das Gefühl hat, unsichtbar zu sein »."},
 ]}],

"hoeren": [{
 "cle": "m06-hoeren-01",
 "titre_de": "Ein Anruf bei der Versicherung",
 "titre_fr": "Un appel à l'assurance",
 "niveau": "B1", "minutes": 12,
 "consigne_fr": "Lisez le dialogue à deux voix, puis répondez aux questions.",
 "transcription": [
   ["Mitarbeiterin", "Guten Tag, Sie sprechen mit Frau Dorn von der Versicherung. Was kann ich für Sie tun?"],
   ["Kunde", "Ich habe einen Brief bekommen, in dem steht, dass mein Beitrag steigt."],
   ["Mitarbeiterin", "Das stimmt. Ihr Vertrag hat sich zum ersten Januar geändert, weil Sie ein neues Auto angemeldet haben."],
   ["Kunde", "Aber ich habe das alte Auto abgemeldet! Ich fahre nur noch ein Auto."],
   ["Mitarbeiterin", "Dann sehe ich das falsch im System. Wenn Sie mir die Abmeldung schicken, korrigiere ich das sofort."],
   ["Kunde", "Und was ist mit dem Betrag, den ich schon bezahlt habe?"],
   ["Mitarbeiterin", "Den bekommen Sie zurück, damit Sie keine Nachteile haben."],
   ["Kunde", "Gut. Dann schicke ich Ihnen die Bestätigung noch heute."],
   ["Mitarbeiterin", "Sehr gut. Sobald Sie mir das Dokument schicken, schicke ich Ihnen den korrigierten Vertrag."],
 ],
 "questions": [
   {"q": "Pourquoi le client téléphone-t-il ?",
    "type": "qcm", "choix": ["Il veut résilier son contrat", "Il a reçu un courrier annonçant une hausse", "Il cherche un nouveau contrat"],
    "bonne": 1, "explication": "« ein Brief …, in dem steht, dass mein Beitrag steigt »."},
   {"q": "Pourquoi la cotisation a-t-elle augmenté ?",
    "type": "qcm", "choix": ["Le client a déclaré une nouvelle voiture", "Les tarifs généraux ont augmenté", "Le client a eu un accident"],
    "bonne": 0, "explication": "« weil Sie ein neues Auto angemeldet haben » — erreur du système."},
   {"q": "Que doit envoyer le client ?",
    "type": "qcm", "choix": ["La preuve de radiation de l'ancienne voiture", "Son permis de conduire", "Une photo du véhicule"],
    "bonne": 0, "explication": "« Wenn Sie mir die Abmeldung schicken » : la confirmation de radiation."},
   {"q": "Que devient le montant déjà payé ?",
    "type": "qcm", "choix": ["Il est perdu", "Il est remboursé", "Il est reporté sur l'année suivante"],
    "bonne": 1, "explication": "« Den bekommen Sie zurück »."},
 ]}],

"schreiben": [{
 "cle": "m06-schreiben-01",
 "titre_de": "Ein Brief an die Zukunft",
 "titre_fr": "Une lettre au futur",
 "niveau": "B1", "minutes": 30,
 "longueur": "90 à 110 mots",
 "consigne_fr": ("Écrivez une lettre à vous-même dans cinq ans. Employez **le "
                 "futur I** au moins trois fois, **deux relatifs** (der, die "
                 "ou das) et une **n subordonnée en wenn**."),
 "points_obligatoires": [
   "Où vous vivrez et avec qui.",
   "Ce que vous ferez professionnellement.",
   "Un souhait personnel.",
   "Une question à votre vous futur.",
 ],
 "modele_de": ["Liebes Ich in fünf Jahren,\n\nich schreibe dir, weil ich wissen möchte, ob unsere Pläne funktioniert haben. Wenn alles gut läuft, wirst du in einer größeren Wohnung leben, die ein Zimmer mehr hat. Du wirst hoffentlich noch mit Hery zusammen sein, der immer noch zu laut Musik hört.\n\nBeruflich werde ich eine Ausbildung beenden, die mir wirklich gefällt. Vielleicht arbeitest du in einem Büro mit Blick auf den Fluss.\n\nIch wünsche mir, dass du nicht vergessen hast, wie wichtig Freunde sind. Und sag mir ehrlich: Hast du immer noch Angst vor dem Schwimmen?\n\nDeine Miora"],
 "modele_fr": ["Chère moi dans cinq ans,\n\nje t'écris parce que je veux savoir si nos plans ont fonctionné. Si tout se passe bien, tu vivras dans un appartement plus grand, qui a une pièce de plus. Tu seras, je l'espère, encore avec Hery, qui écoute toujours la musique trop fort.\n\nProfessionnellement, je terminerai une formation qui me plaît vraiment. Peut-être travailleras-tu dans un bureau avec vue sur le fleuve.\n\nJe souhaite que tu n'aies pas oublié l'importance des amis. Et dis-moi honnêtement : as-tu encore peur de nager ?\n\nTa Miora"],
 "grille": [
   {"critere": "Contenu", "points": 5, "attendu": "les quatre points, avec des détails personnels plutôt que des formules vagues."},
   {"critere": "Structure", "points": 5, "attendu": "adresse personnelle, trois paragraphes, question finale, signature."},
   {"critere": "Grammaire", "points": 5, "attendu": "futur I correct (werden + infinitif en fin), deux relatifs bien accordés, wenn avec verbe final."},
   {"critere": "Style", "points": 5, "attendu": "registre intime, tutoiement cohérent, images concrètes."},
 ],
 "barreme_fr": "20 points. Réussite à **12/20**. Attention : dans une lettre à soi-même, le tutoiement doit rester constant.",
}],

"sprechen": [{
 "cle": "m06-sprechen-01",
 "titre_de": "Über die Zukunft sprechen",
 "titre_fr": "Parler de l'avenir",
 "niveau": "B1", "minutes": 16,
 "consigne_fr": "Trois tâches, à voix haute, avec un chronomètre.",
 "taches": [
   {"titre": "Teil 1 — Meine Pläne",
    "consigne_fr": "Présentez en 60 secondes deux projets : un professionnel, un personnel.",
    "modele_de": "In den nächsten zwei Jahren werde ich meine Ausbildung beenden. Danach möchte ich in einem Krankenhaus arbeiten, weil ich dort mit Menschen zu tun habe. Privat werde ich wahrscheinlich umziehen, damit ich näher bei meiner Familie bin.",
    "modele_fr": "Dans les deux prochaines années, je terminerai ma formation. Ensuite, j'aimerais travailler dans un hôpital, car j'y aurai affaire à des gens. Sur le plan privé, je déménagerai probablement pour être plus près de ma famille.",
    "expressions": [["In den nächsten zwei Jahren …", "Dans les deux prochaines années …"],
                    ["Danach möchte ich …", "Ensuite, j'aimerais …"],
                    ["damit ich …", "pour que je …"]]},
   {"titre": "Teil 2 — Vermutungen äußern",
    "consigne_fr": "Regardez une photo de votre choix et faites trois suppositions sur la situation.",
    "modele_de": "Auf dem Bild sehe ich eine Frau, die auf einem Bahnsteig steht. Vielleicht wartet sie auf einen Zug, der Verspätung hat. Sie könnte auch Abschied nehmen — dafür spricht ihr Gesichtsausdruck. Ich vermute, dass sie jemanden besucht hat, der weit weg wohnt.",
    "modele_fr": "Sur l'image, je vois une femme qui se tient sur un quai. Peut-être attend-elle un train qui a du retard. Elle pourrait aussi prendre congé — l'expression de son visage le suggère. Je suppose qu'elle a rendu visite à quelqu'un qui habite loin.",
    "expressions": [["Vielleicht …", "Peut-être …"],
                    ["Sie könnte …", "Elle pourrait …"],
                    ["Ich vermute, dass …", "Je suppose que …"]]},
   {"titre": "Teil 3 — Über eine Entscheidung sprechen",
    "consigne_fr": "Racontez une décision importante que vous devrez prendre, et les deux options possibles.",
    "modele_de": "Nächstes Jahr muss ich entscheiden, ob ich studiere oder arbeite. Wenn ich studiere, werde ich weniger Geld haben, aber bessere Chancen später. Wenn ich arbeite, kann ich Erfahrung sammeln, aber ich verliere vielleicht ein Jahr. Ich würde lieber studieren, weil ich noch jung bin.",
    "modele_fr": "L'année prochaine, je devrai décider si j'étudie ou si je travaille. Si j'étudie, j'aurai moins d'argent, mais de meilleures chances plus tard. Si je travaille, je peux acquérir de l'expérience, mais je perds peut-être un an. Je préférerais étudier, car je suis encore jeune.",
    "expressions": [["Ich muss entscheiden, ob …", "Je dois décider si …"],
                    ["Wenn ich …, werde ich …", "Si je …, je …"],
                    ["Ich würde lieber …, weil …", "Je préférerais …, parce que …"]]},
 ],
 "critere_auto_evaluation": [
   "J'ai employé le futur I au moins trois fois.",
   "J'ai formulé deux suppositions avec könnte ou vermutlich.",
   "J'ai comparé deux options avec wenn.",
   "J'ai donné une raison personnelle, pas une généralité.",
   "J'ai parlé 60 secondes par tâche.",
 ],
}]}})


# ==========================================================================
# Module 7
# ==========================================================================
COMPETENCES.update({"m07": {

"lesen": [{
 "cle": "m07-lesen-01",
 "titre_de": "Nach zwanzig Jahren ein Wiedersehen",
 "titre_fr": "Des retrouvailles après vingt ans",
 "niveau": "B1", "minutes": 15,
 "consigne_fr": "Lisez le texte, puis répondez. Notez au passage les verbes au plus-que-parfait.",
 "texte": [{"titre": "Nach zwanzig Jahren ein Wiedersehen", "paragraphes": [
   ("Als Vola ihren Bruder nach zwanzig Jahren wieder traf, erkannte sie ihn "
    "zuerst nicht. Sie hatten sich das letzte Mal gesehen, als ihre Mutter "
    "noch lebte — damals war Vola neunzehn und ihr Bruder sechzehn. Danach "
    "war er nach Frankreich gegangen, und die beiden hatten den Kontakt "
    "verloren."),
   ("„Ich hatte ihm hundertmal schreiben wollen“, erzählt sie. „Aber ich "
    "hatte jedes Mal das Gefühl, dass es zu spät war.“ Erst als eine "
    "gemeinsame Tante starb, trafen sie sich auf der Beerdigung. „Er stand "
    "da mit grauen Haaren. Ich hätte ihn fast nicht angesprochen.“"),
   ("Sie gingen anschließend in ein Café und sprachen sechs Stunden lang. "
    "„Wir haben beide geweint“, sagt Vola. „Nicht aus Trauer, sondern weil "
    "wir so viel Zeit verloren hatten.“ Heute telefonieren sie jeden "
    "Sonntag, und im Sommer fährt Vola zu ihm."),
   ("Was hat sich verändert? „Ich habe gelernt, dass man nicht auf den "
    "richtigen Moment warten soll. Der richtige Moment ist heute.“"),
 ]}],
 "vocabulaire_aide": [
   ["das Wiedersehen", "les retrouvailles"],
   ["erkennen", "reconnaître"],
   ["der Kontakt", "le contact"],
   ["die Beerdigung", "l'enterrement"],
   ["die Trauer", "le deuil, la tristesse"],
   ["verlieren", "perdre"],
 ],
 "questions": [
   {"q": "Warum erkannte Vola ihren Bruder nicht sofort ?",
    "type": "qcm", "choix": ["Il avait changé de visage", "Vingt années avaient passé et il avait les cheveux gris", "Il portait des lunettes"],
    "bonne": 1, "explication": "« Er stand da mit grauen Haaren. Ich hätte ihn fast nicht angesprochen »."},
   {"q": "Pourquoi les deux se sont-ils retrouvés ?",
    "type": "qcm", "choix": ["À un anniversaire", "À l'enterrement d'une tante", "Au travail"],
    "bonne": 1, "explication": "« Erst als eine gemeinsame Tante starb, trafen sie sich auf der Beerdigung »."},
   {"q": "Pourquoi Vola n'a-t-elle pas écrit plus tôt ?",
    "type": "qcm", "choix": ["Elle n'avait pas son adresse", "Elle pensait qu'il était trop tard", "Son frère avait refusé"],
    "bonne": 1, "explication": "« ich hatte jedes Mal das Gefühl, dass es zu spät war »."},
   {"q": "Combien de temps ont-ils parlé ce jour-là ?",
    "type": "qcm", "choix": ["Deux heures", "Six heures", "Toute la nuit"],
    "bonne": 1, "explication": "« sprachen sechs Stunden lang »."},
   {"q": "Quelle leçon tire Vola de cette histoire ?",
    "type": "qcm", "choix": ["Qu'il faut attendre le bon moment", "Que le bon moment, c'est aujourd'hui", "Qu'il faut éviter la famille"],
    "bonne": 1, "explication": "« Der richtige Moment ist heute » — l'exact contraire de ce qu'elle avait fait."},
 ]}],

"hoeren": [{
 "cle": "m07-hoeren-01",
 "titre_de": "Ein Gespräch über ein Missverständnis",
 "titre_fr": "Une conversation sur un malentendu",
 "niveau": "B1", "minutes": 12,
 "consigne_fr": "Lisez le dialogue à deux voix, puis répondez.",
 "transcription": [
   ["Mialy", "Du warst gestern so still. Habe ich etwas falsch gemacht?"],
   ["Hery", "Nein, überhaupt nicht. Ich war einfach müde."],
   ["Mialy", "Ich habe gedacht, du bist sauer, weil ich die Pläne geändert habe."],
   ["Hery", "Nein. Aber ehrlich gesagt war ich etwas enttäuscht, dass du nichts gesagt hast, bevor du den Termin verschoben hast."],
   ["Mialy", "Das tut mir leid. Ich hätte anrufen sollen."],
   ["Hery", "Schon gut. Ich hätte auch sagen können, was los ist, statt zu schweigen."],
   ["Mialy", "Also war es ein Missverständnis."],
   ["Hery", "Genau. Wir sollten öfter offen reden, bevor wir uns ärgern."],
 ],
 "questions": [
   {"q": "Pourquoi Hery était-il silencieux ?",
    "type": "qcm", "choix": ["Il était fâché", "Il était fatigué", "Il était malade"],
    "bonne": 1, "explication": "« Ich war einfach müde »."},
   {"q": "Qu'est-ce que Mialy craignait ?",
    "type": "qcm", "choix": ["Que Hery soit fâché à cause du changement de plan", "Que Hery parte", "Que Hery ne l'aime plus"],
    "bonne": 0, "explication": "« Ich habe gedacht, du bist sauer, weil ich die Pläne geändert habe »."},
   {"q": "Qu'a réellement ressenti Hery ?",
    "type": "qcm", "choix": ["De la colère", "De la déception", "De l'indifférence"],
    "bonne": 1, "explication": "« war ich etwas enttäuscht » — déçu, déception."},
   {"q": "Quelle leçon tire Hery de l'échange ?",
    "type": "qcm", "choix": ["Parler ouvertement avant de s'énerver", "Éviter les plans ensemble", "S'excuser plus souvent"],
    "bonne": 0, "explication": "« Wir sollten öfter offen reden, bevor wir uns ärgern »."},
 ]}],

"schreiben": [{
 "cle": "m07-schreiben-01",
 "titre_de": "Einen Konflikt schildern",
 "titre_fr": "Décrire un conflit",
 "niveau": "B1", "minutes": 30,
 "longueur": "80 à 100 mots",
 "consigne_fr": ("Racontez un malentendu ou un conflit que vous avez vécu. "
                 "Employez **le plus-que-parfait** au moins deux fois, une "
                 "subordonnée avec **bevor** et une avec **nachdem**."),
 "points_obligatoires": [
   "Ce qui s'est passé, dans l'ordre.",
   "Ce que vous aviez pensé à tort.",
   "Comment le malentendu s'est résolu.",
   "Ce que vous en avez appris.",
 ],
 "modele_de": ["Letzten Monat hatte ich einen Streit mit meiner Mitbewohnerin. Ich hatte ihr gesagt, dass ich am Abend Besuch bekomme, aber danach hatte ich es wieder vergessen zu wiederholen.\n\nAls ich nach Hause kam, war sie sehr wütend, weil sie überrascht wurde. Ich hatte nicht verstanden, warum sie so reagierte. Erst nachdem wir ruhig gesprochen hatten, merkte ich, dass sie Recht hatte.\n\nIch habe gelernt, dass man Absprachen aufschreiben sollte, bevor man sie vergisst."],
 "modele_fr": ["Le mois dernier, j'ai eu une dispute avec ma colocataire. Je lui avais dit que j'aurais de la visite le soir, mais j'avais ensuite oublié de le répéter.\n\nQuand je suis rentré, elle était très en colère, parce qu'elle avait été surprise. Je n'avais pas compris pourquoi elle réagissait ainsi. Ce n'est qu'après avoir parlé calmement que j'ai compris qu'elle avait raison.\n\nJ'ai appris qu'il faut noter les accords avant de les oublier."],
 "grille": [
   {"critere": "Contenu", "points": 5, "attendu": "les quatre points, avec une chronologie claire des deux passés."},
   {"critere": "Structure", "points": 5, "attendu": "situation, malentendu, résolution, leçon — un paragraphe chacun."},
   {"critere": "Grammaire", "points": 5, "attendu": "plus-que-parfait correct, bevor et nachdem avec le bon ordre des temps."},
   {"critere": "Nuance", "points": 5, "attendu": "vocabulaire des émotions, reconnaissance de sa part de responsabilité."},
 ],
 "barreme_fr": "20 points. Réussite à **12/20**. Le plus-que-parfait doit marquer l'antériorité, pas remplacer le parfait.",
}],

"sprechen": [{
 "cle": "m07-sprechen-01",
 "titre_de": "Gefühle und Konflikte",
 "titre_fr": "Sentiments et conflits",
 "niveau": "B1", "minutes": 16,
 "consigne_fr": "Trois tâches orales, à voix haute.",
 "taches": [
   {"titre": "Teil 1 — Gefühle beschreiben",
    "consigne_fr": "Décrivez trois situations et les émotions qu'elles provoquent chez vous.",
    "modele_de": "Wenn ich vor einer Prüfung sitze, bin ich nervös, aber auch konzentriert. Wenn jemand zu spät kommt, ohne anzurufen, bin ich enttäuscht. Und wenn ich nach einer Woche Arbeit Freunde treffe, bin ich einfach glücklich.",
    "modele_fr": "Quand je suis devant un examen, je suis nerveux, mais aussi concentré. Quand quelqu'un arrive en retard sans appeler, je suis déçu. Et quand je retrouve des amis après une semaine de travail, je suis simplement heureux.",
    "expressions": [["Wenn ich …, bin ich …", "Quand je …, je suis …"],
                    ["nervös / enttäuscht / erleichtert", "nerveux / déçu / soulagé"],
                    ["einfach glücklich", "simplement heureux"]]},
   {"titre": "Teil 2 — Einen Konflikt schildern",
    "consigne_fr": "Racontez un malentendu en 90 secondes, en respectant la chronologie.",
    "modele_de": "Vor einem Jahr hatte ich Streit mit einem Kollegen. Ich hatte eine E-Mail geschrieben, die er falsch verstanden hatte. Bevor wir darüber redeten, war die Stimmung schlecht. Nachdem wir uns hingesetzt hatten, war klar, dass es ein Missverständnis war.",
    "modele_fr": "Il y a un an, j'ai eu une dispute avec un collègue. J'avais écrit un courriel qu'il avait mal compris. Avant que nous en parlions, l'ambiance était mauvaise. Après que nous nous étions assis, il était clair que c'était un malentendu.",
    "expressions": [["Vor einem Jahr hatte ich Streit mit …", "Il y a un an, j'ai eu une dispute avec …"],
                    ["Bevor wir …, war …", "Avant que nous …, … était …"],
                    ["Nachdem wir …, war klar, dass …", "Après que nous …, il était clair que …"]]},
   {"titre": "Teil 3 — Sich entschuldigen und reagieren",
    "consigne_fr": "Excusez-vous pour un retard, puis réagissez à l'excuse de votre partenaire.",
    "modele_de": "Es tut mir wirklich leid, dass ich zu spät bin. Der Bus ist ausgefallen, und ich hatte kein Handy dabei. — Kein Problem, das kann passieren. Ich war nur besorgt.",
    "modele_fr": "Je suis vraiment désolé d'être en retard. Le bus a été supprimé et je n'avais pas mon téléphone. — Pas de problème, cela peut arriver. J'étais juste inquiet.",
    "expressions": [["Es tut mir wirklich leid, dass …", "Je suis vraiment désolé que …"],
                    ["Der Bus ist ausgefallen", "Le bus a été supprimé"],
                    ["Kein Problem, das kann passieren.", "Pas de problème, cela peut arriver."]]},
 ],
 "critere_auto_evaluation": [
   "J'ai nommé au moins cinq émotions différentes.",
   "J'ai utilisé le plus-que-parfait pour l'antériorité.",
   "J'ai employé bevor et nachdem correctement.",
   "J'ai reconnu ma part de responsabilité dans le conflit.",
   "J'ai réagi à mon partenaire au moins deux fois.",
 ],
}]}})


# ==========================================================================
# Module 8
# ==========================================================================
COMPETENCES.update({"m08": {

"lesen": [{
 "cle": "m08-lesen-01",
 "titre_de": "Der Tag, an dem ich das Rauchen aufgab",
 "titre_fr": "Le jour où j'ai arrêté de fumer",
 "niveau": "B1", "minutes": 15,
 "consigne_fr": "Lisez le texte, puis répondez. Repérez les négations : nicht, kein et nur.",
 "texte": [{"titre": "Der Tag, an dem ich das Rauchen aufgab", "paragraphes": [
   ("Tobias rauchte fünfzehn Jahre lang. „Ich habe nicht aufgehört, weil ich "
    "es nicht wollte, sondern weil ich es nicht konnte“, sagt er. Er hatte "
    "dreimal versucht aufzuhören — jedes Mal nur drei Wochen durchgehalten."),
   ("Der Wechsel kam nicht plötzlich. Sein Arzt sagte ihm bei einer "
    "Routineuntersuchung, dass seine Lunge nicht mehr in Ordnung war. „Er "
    "hat mir keine Angst gemacht, aber er hat mir die Zahlen gezeigt. Das "
    "war schlimmer als jede Warnung.“"),
   ("Tobias brauchte keinen festen Termin. Er hörte am Tag nach dem Gespräch "
    "auf, ohne Pflaster und ohne Ersatzprodukte. „Ich habe mir nur eine Regel "
    "gegeben: keine einzige Zigarette, auch nicht ‚nur eine‘.“ Seitdem sind "
    "vier Jahre vergangen."),
   ("Was ihm geholfen hat? Nicht der Wille allein, sondern ein neuer "
    "Alltag. „Ich habe jeden Morgen eine halbe Stunde spazieren gehen "
    "müssen, weil ich sonst nicht wusste, wohin mit meinen Händen.“ Heute "
    "sagt er: „Ich rieche wieder alles. Das ist kein kleines Glück.“"),
 ]}],
 "vocabulaire_aide": [
   ["aufhören", "arrêter"],
   ["die Lunge", "le poumon"],
   ["die Routineuntersuchung", "le bilan de routine"],
   ["das Pflaster", "le patch"],
   ["die Warnung", "l'avertissement"],
   ["riechen", "sentir (une odeur)"],
 ],
 "questions": [
   {"q": "Warum hatte Tobias nicht aufgehört ?",
    "type": "qcm", "choix": ["Il ne voulait pas", "Il n'y arrivait pas", "Son médecin le lui déconseillait"],
    "bonne": 1, "explication": "« nicht weil ich es nicht wollte, sondern weil ich es nicht konnte »."},
   {"q": "Qu'est-ce qui a déclenché sa décision ?",
    "type": "qcm", "choix": ["Une maladie grave", "Un bilan médical de routine", "La naissance de son enfant"],
    "bonne": 1, "explication": "« bei einer Routineuntersuchung »."},
   {"q": "A-t-il utilisé des patchs ?",
    "type": "qcm", "choix": ["Oui, pendant un an", "Non, il a arrêté sans rien", "Oui, mais seulement un mois"],
    "bonne": 1, "explication": "« ohne Pflaster und ohne Ersatzprodukte »."},
   {"q": "Quelle règle s'est-il donnée ?",
    "type": "qcm", "choix": ["Fumer une seule cigarette par jour", "Aucune cigarette, sans exception", "Fumer seulement le soir"],
    "bonne": 1, "explication": "« keine einzige Zigarette, auch nicht ‚nur eine‘ »."},
   {"q": "Quel changement quotidien l'a aidé ?",
    "type": "qcm", "choix": ["Une demi-heure de marche chaque matin", "Un travail physique", "Des exercices de respiration"],
    "bonne": 0, "explication": "« jeden Morgen eine halbe Stunde spazieren gehen »."},
 ]}],

"hoeren": [{
 "cle": "m08-hoeren-01",
 "titre_de": "Beim Arzt",
 "titre_fr": "Chez le médecin",
 "niveau": "B1", "minutes": 12,
 "consigne_fr": "Lisez le dialogue à deux voix, puis répondez aux questions.",
 "transcription": [
   ["Ärztin", "Was kann ich für Sie tun?"],
   ["Patient", "Ich habe seit drei Tagen Kopfschmerzen, und ich schlafe schlecht."],
   ["Ärztin", "Haben Sie Fieber?"],
   ["Patient", "Nein, kein Fieber. Aber ich bin müde, auch morgens."],
   ["Ärztin", "Nehmen Sie Medikamente?"],
   ["Patient", "Nur abends eine Tablette, aber die hilft nicht mehr."],
   ["Ärztin", "Sie brauchen kein neues Medikament. Sie müssen sich nicht mehr Tabletten kaufen — Sie müssen eine Pause machen. Arbeiten Sie am Wochenende?"],
   ["Patient", "Ja, oft. Ich habe keine Zeit für mich."],
   ["Ärztin", "Dann nehmen Sie sich eine Woche Urlaub. Das ist keine Empfehlung, das ist ein Rezept."],
 ],
 "questions": [
   {"q": "Depuis combien de temps le patient a-t-il mal à la tête ?",
    "type": "qcm", "choix": ["Un jour", "Trois jours", "Trois semaines"],
    "bonne": 1, "explication": "« seit drei Tagen »."},
   {"q": "A-t-il de la fièvre ?",
    "type": "qcm", "choix": ["Oui, légère", "Non", "Il ne sait pas"],
    "bonne": 1, "explication": "« Nein, kein Fieber » — négation par kein."},
   {"q": "Que lui prescrit le médecin ?",
    "type": "qcm", "choix": ["Un nouveau médicament", "Une semaine de congé", "Des analyses de sang"],
    "bonne": 1, "explication": "« Sie brauchen kein neues Medikament … nehmen Sie sich eine Woche Urlaub »."},
   {"q": "Quel est le problème de fond du patient ?",
    "type": "qcm", "choix": ["Il travaille aussi le week-end et n'a pas de temps pour lui", "Il mange mal", "Il fait trop de sport"],
    "bonne": 0, "explication": "« Arbeiten Sie am Wochenende? Ja, oft. Ich habe keine Zeit für mich »."},
 ]}],

"schreiben": [{
 "cle": "m08-schreiben-01",
 "titre_de": "Ein Ratgebertext für Freunde",
 "titre_fr": "Un texte de conseils pour des amis",
 "niveau": "B1", "minutes": 30,
 "longueur": "80 à 100 mots",
 "consigne_fr": ("Écrivez un court texte de conseils sur le sommeil, le "
                 "stress ou l'alimentation. Employez **nicht** et **kein** "
                 "correctement, **brauchen + nur + zu**, **entweder … oder** "
                 "et **zwar …, aber**."),
 "points_obligatoires": [
   "Le problème visé.",
   "Un conseil à faire.",
   "Un conseil à ne pas faire.",
   "Une phrase de conclusion encourageante.",
 ],
 "modele_de": ["Viele Menschen schlafen schlecht, weil sie abends noch am Handy sitzen. Du brauchst nicht gleich alles zu ändern: Fang mit einer kleinen Regel an.\n\nDu solltest das Handy eine Stunde vor dem Schlafen weglegen — du musst es nicht ausschalten, aber leg es in ein anderes Zimmer. Trinke abends keinen Kaffee und mach keinen Sport direkt vor dem Schlafen.\n\nEntweder du gehst früher ins Bett oder du stehst morgens eine halbe Stunde später auf. Beides ist besser als gar nichts. Du brauchst nur anzufangen."],
 "modele_fr": ["Beaucoup de gens dorment mal parce qu'ils restent sur leur téléphone le soir. Tu n'as pas besoin de tout changer d'un coup : commence par une petite règle.\n\nTu devrais poser ton téléphone une heure avant de dormir — tu n'es pas obligé de l'éteindre, mais mets-le dans une autre pièce. Ne bois pas de café le soir et ne fais pas de sport juste avant de dormir.\n\nSoit tu te couches plus tôt, soit tu te lèves une demi-heure plus tard le matin. Les deux valent mieux que rien. Tu n'as qu'à commencer."],
 "grille": [
   {"critere": "Contenu", "points": 5, "attendu": "les quatre points, avec des conseils réalisables et concrets."},
   {"critere": "Structure", "points": 5, "attendu": "problème, conseils positifs, conseils négatifs, conclusion."},
   {"critere": "Grammaire", "points": 5, "attendu": "nicht et kein bien placés, brauchen + nur + zu, entweder … oder."},
   {"critere": "Ton", "points": 5, "attendu": "tutoiement, ton encourageant sans injonction, verbes de conseil (solltest, könntest)."},
 ],
 "barreme_fr": "20 points. Réussite à **12/20**. Ne pas confondre nicht (verbe) et kein (nom) : les deux dans la même phrase se neutralisent.",
}],

"sprechen": [{
 "cle": "m08-sprechen-01",
 "titre_de": "Gesundheit und Alltag",
 "titre_fr": "Santé et quotidien",
 "niveau": "B1", "minutes": 16,
 "consigne_fr": "Trois tâches orales, à voix haute.",
 "taches": [
   {"titre": "Teil 1 — Ein Problem beim Arzt beschreiben",
    "consigne_fr": "Décrivez un problème de santé à un médecin, en donnant la durée, les symptômes et ce que vous avez essayé.",
    "modele_de": "Ich habe seit einer Woche Rückenschmerzen. Morgens ist es am schlimmsten. Ich habe schon versucht, mehr zu gehen und weniger lange zu sitzen, aber es hilft nur wenig. Ich nehme keine Tabletten, weil ich sie nicht mag.",
    "modele_fr": "J'ai mal au dos depuis une semaine. Le matin, c'est le pire. J'ai déjà essayé de marcher plus et de rester moins longtemps assis, mais cela n'aide que peu. Je ne prends pas de comprimés, parce que je ne les aime pas.",
    "expressions": [["Ich habe seit … Schmerzen", "J'ai mal … depuis …"],
                    ["am schlimmsten", "le pire"],
                    ["Ich nehme keine Tabletten", "Je ne prends pas de comprimés"]]},
   {"titre": "Teil 2 — Ratschläge geben",
    "consigne_fr": "Un ami dort mal. Donnez trois conseils : un à faire, un à éviter, un au choix.",
    "modele_de": "Du solltest abends eine halbe Stunde ohne Bildschirm verbringen. Du musst nicht alles sofort ändern — fang mit einer Regel an. Entweder du gehst früher ins Bett oder du machst einen kurzen Spaziergang vor dem Schlafen.",
    "modele_fr": "Tu devrais passer une demi-heure sans écran le soir. Tu n'as pas besoin de tout changer tout de suite — commence par une règle. Soit tu te couches plus tôt, soit tu fais une courte promenade avant de dormir.",
    "expressions": [["Du solltest …", "Tu devrais …"],
                    ["Du musst nicht …", "Tu n'es pas obligé de …"],
                    ["Entweder … oder …", "Soit … soit …"]]},
   {"titre": "Teil 3 — Über Balance sprechen",
    "consigne_fr": "Répondez : Wie finden Sie die Balance zwischen Arbeit und Erholung ? Deux idées, un exemple.",
    "modele_de": "Für mich ist Balance nicht fünfzig-fünfzig. Manchmal arbeite ich mehr, manchmal ruhe ich mich mehr aus. Was mir hilft, ist ein fester Termin für Sport, den ich nicht verschiebe. Ohne diesen Termin würde ich ihn immer verschieben.",
    "modele_fr": "Pour moi, l'équilibre n'est pas du cinquante-cinquante. Parfois je travaille plus, parfois je me repose plus. Ce qui m'aide, c'est un rendez-vous fixe pour le sport, que je ne décale pas. Sans ce rendez-vous, je le décalerais toujours.",
    "expressions": [["Für mich ist … nicht …", "Pour moi, … n'est pas …"],
                    ["Was mir hilft, ist …", "Ce qui m'aide, c'est …"],
                    ["Ohne … würde ich …", "Sans …, je …"]]},
 ],
 "critere_auto_evaluation": [
   "J'ai décrit des symptômes avec une durée précise.",
   "J'ai distingué nicht et kein dans mes phrases.",
   "J'ai donné trois conseils différents.",
   "J'ai employé une forme de politesse ou de conseil (solltest, könntest).",
   "J'ai parlé 60 secondes sans lire mes notes.",
 ],
}]}})


# ==========================================================================
# Module 9
# ==========================================================================
COMPETENCES.update({"m09": {

"lesen": [{
 "cle": "m09-lesen-01",
 "titre_de": "Die Straßenmalerin",
 "titre_fr": "La peintre de rue",
 "niveau": "B1", "minutes": 15,
 "consigne_fr": "Lisez le texte, puis répondez. Observez les adjectifs employés sans article.",
 "texte": [{"titre": "Die Straßenmalerin", "paragraphes": [
   ("Jeden Samstag sitzt Rasoa auf dem Platz vor der Kirche und malt mit "
    "buntem Kreidepulver große Bilder auf den Stein. Sie hat nie eine "
    "Kunstschule besucht. „Ich habe mit dreizehn angefangen, weil ich kein "
    "Geld für Farben hatte. Kreide kostet fast nichts.“"),
   ("Ihre Bilder zeigen meistens Tiere, manchmal auch Gesichter von alten "
    "Menschen. „Alte Gesichter sind schwierig. Man braucht Geduld und gutes "
    "Licht.“ Passanten bleiben stehen, manche fotografieren, wenige geben "
    "Geld. „Ich male nicht für Geld. Aber wenn jemand etwas gibt, kaufe ich "
    "neue Kreide.“"),
   ("Regen ist ihr größter Feind. Ein einziges Gewitter kann sechs Stunden "
    "Arbeit löschen. „Am Anfang war ich wütend. Heute weiß ich: Das Bild "
    "lebt nur einen Tag, so wie alles.“ Sie sagt es ohne Trauer, fast "
    "fröhlich."),
   ("Nächsten Sommer will sie eine Ausstellung machen — in einem leeren "
    "Laden, mit Fotos ihrer vergänglichen Bilder. „Viele Leute sagen, das "
    "sei keine richtige Kunst. Ich antworte: Es ist flüchtig, deshalb ist es "
    "ehrlich.“"),
 ]}],
 "vocabulaire_aide": [
   ["die Kreide", "la craie"],
   ["der Passant", "le passant"],
   ["das Gewitter", "l'orage"],
   ["löschen", "effacer"],
   ["vergänglich", "éphémère"],
   ["flüchtig", "fugitif"],
 ],
 "questions": [
   {"q": "Wo hat Rasoa malen gelernt ?",
    "type": "qcm", "choix": ["Dans une école d'art", "Seule, avec de la craie, faute d'argent", "Avec son père"],
    "bonne": 1, "explication": "« weil ich kein Geld für Farben hatte. Kreide kostet fast nichts »."},
   {"q": "Pourquoi peint-elle ?",
    "type": "qcm", "choix": ["Pour gagner sa vie", "Pour l'argent des passants", "Parce qu'elle aime peindre ; l'argent sert à acheter de la craie"],
    "bonne": 2, "explication": "« Ich male nicht für Geld. Aber wenn jemand etwas gibt, kaufe ich neue Kreide »."},
   {"q": "Quelle est sa plus grande difficulté ?",
    "type": "qcm", "choix": ["Le manque de couleurs", "La pluie", "Les critiques des passants"],
    "bonne": 1, "explication": "« Regen ist ihr größter Feind »."},
   {"q": "Comment réagit-elle à la destruction d'une œuvre ?",
    "type": "qcm", "choix": ["Avec colère", "Avec tristesse", "Avec une forme d'acceptation joyeuse"],
    "bonne": 2, "explication": "« Sie sagt es ohne Trauer, fast fröhlich »."},
   {"q": "Que prépare-t-elle pour l'été suivant ?",
    "type": "qcm", "choix": ["Un cours de dessin", "Une exposition de photos de ses œuvres", "Une vente de tableaux"],
    "bonne": 1, "explication": "« eine Ausstellung … mit Fotos ihrer vergänglichen Bilder »."},
 ]}],

"hoeren": [{
 "cle": "m09-hoeren-01",
 "titre_de": "Ein Besuch in der Ausstellung",
 "titre_fr": "Une visite d'exposition",
 "niveau": "B1", "minutes": 12,
 "consigne_fr": "Lisez le dialogue à deux voix, puis répondez.",
 "transcription": [
   ["Führerin", "Willkommen. Diese Ausstellung zeigt moderne Fotografie aus fünf Ländern."],
   ["Besucherin", "Warum sind die Bilder so... leer? Es ist fast nichts darauf."],
   ["Führerin", "Das ist Absicht. Die Fotografin arbeitet mit leerem Raum. Sie will zeigen, dass Stille auch eine Geschichte ist."],
   ["Besucherin", "Ich verstehe. Und das große Bild dort?"],
   ["Führerin", "Es ist das teuerste Werk der Ausstellung. Man sieht nur einen alten Stuhl vor einer weißen Wand."],
   ["Besucherin", "Ehrlich gesagt finde ich es langweilig."],
   ["Führerin", "Viele sagen das. Aber bleiben Sie eine Minute davor stehen — dann sehen Sie etwas."],
   ["Besucherin", "Ah, jetzt sehe ich eine kleine Katze auf dem Stuhl."],
   ["Führerin", "Genau. Kunst braucht manchmal nur Geduld."],
 ],
 "questions": [
   {"q": "Que montre l'exposition ?",
    "type": "qcm", "choix": ["De la photographie moderne de cinq pays", "De la peinture classique", "Des sculptures en bois"],
    "bonne": 0, "explication": "« moderne Fotografie aus fünf Ländern »."},
   {"q": "Pourquoi les images paraissent-elles vides ?",
    "type": "qcm", "choix": ["L'artiste a oublié de les remplir", "C'est volontaire : le vide raconte une histoire", "Les photos sont mal imprimées"],
    "bonne": 1, "explication": "« Das ist Absicht … Stille auch eine Geschichte ist »."},
   {"q": "Quel est le sujet de l'image la plus chère ?",
    "type": "qcm", "choix": ["Une vieille chaise devant un mur blanc", "Un paysage de mer", "Un portrait d'enfant"],
    "bonne": 0, "explication": "« nur einen alten Stuhl vor einer weißen Wand »."},
   {"q": "Qu'est-ce que la visiteuse finit par remarquer ?",
    "type": "qcm", "choix": ["Un chat sur la chaise", "Une inscription", "Un reflet dans le mur"],
    "bonne": 0, "explication": "« eine kleine Katze auf dem Stuhl »."},
 ]}],

"schreiben": [{
 "cle": "m09-schreiben-01",
 "titre_de": "Ein Kunstwerk beschreiben und bewerten",
 "titre_fr": "Décrire et évaluer une œuvre",
 "niveau": "B1", "minutes": 30,
 "longueur": "80 à 100 mots",
 "consigne_fr": ("Décrivez une œuvre que vous avez vue (image, film, "
                 "musique) et donnez votre avis. Employez **quatre adjectifs "
                 "déclinés**, **deux adjectifs employés comme adverbes** et "
                 "**deux degrés d'appréciation** (total, ziemlich, eher)."),
 "points_obligatoires": [
   "Ce que représente l'œuvre.",
   "Deux détails précis.",
   "Votre avis avec une raison.",
   "À qui vous la recommanderiez.",
 ],
 "modele_de": ["Ich habe letzte Woche ein Konzert in einem kleinen Saal gehört. Gespielt wurde klassische Musik mit einem alten Klavier und einer jungen Sängerin. Ihr ruhiges Lied war fast traurig, aber wunderschön.\n\nBesonders gut gefiel mir, wie sie lange Pausen aushielt. Das wirkt einfach, ist aber schwierig. Ich finde solche Konzerte ehrlicher als große Shows.\n\nIch würde das Konzert allen empfehlen, die keine laute Musik mögen."],
 "modele_fr": ["La semaine dernière, j'ai entendu un concert dans une petite salle. On jouait de la musique classique avec un vieux piano et une jeune chanteuse. Leur chanson calme était presque triste, mais magnifique.\n\nJ'ai particulièrement aimé sa façon de tenir les longues pauses. Cela paraît simple, mais c'est difficile. Je trouve ce genre de concerts plus honnête que les grands spectacles.\n\nJe recommanderais ce concert à tous ceux qui n'aiment pas la musique forte."],
 "grille": [
   {"critere": "Contenu", "points": 5, "attendu": "les quatre points, avec deux détails observables plutôt que des adjectifs vagues."},
   {"critere": "Structure", "points": 5, "attendu": "description, détails, avis argumenté, recommandation."},
   {"critere": "Grammaire", "points": 5, "attendu": "adjectifs déclinés correctement (au moins quatre), adverbes non déclinés (deux)."},
   {"critere": "Précision", "points": 5, "attendu": "vocabulaire des arts, comparatifs, pas de répétition de « schön »."},
 ],
 "barreme_fr": "20 points. Réussite à **12/20**. Un avis sans raison ne compte pas comme argument.",
}],

"sprechen": [{
 "cle": "m09-sprechen-01",
 "titre_de": "Kunst beschreiben und bewerten",
 "titre_fr": "Décrire et évaluer l'art",
 "niveau": "B1", "minutes": 16,
 "consigne_fr": "Trois tâches orales, à voix haute.",
 "taches": [
   {"titre": "Teil 1 — Ein Bild beschreiben",
    "consigne_fr": "Décrivez une image en 60 secondes, du premier plan à l'arrière-plan.",
    "modele_de": "Auf dem Bild sehe ich eine Straße nach dem Regen. Im Vordergrund liegt eine alte Zeitung auf dem Boden. In der Mitte steht eine Frau mit einem roten Schirm. Im Hintergrund sieht man graue Häuser und einen kleinen Baum.",
    "modele_fr": "Sur l'image, je vois une rue après la pluie. Au premier plan, un vieux journal traîne par terre. Au milieu, une femme se tient avec un parapluie rouge. À l'arrière-plan, on voit des maisons grises et un petit arbre.",
    "expressions": [["Im Vordergrund …", "Au premier plan …"],
                    ["In der Mitte …", "Au milieu …"],
                    ["Im Hintergrund …", "À l'arrière-plan …"]]},
   {"titre": "Teil 2 — Eine Meinung begründen",
    "consigne_fr": "Donnez votre avis sur cette phrase : « Straßenkunst ist keine richtige Kunst. » Deux arguments.",
    "modele_de": "Ich finde diese Meinung falsch. Erstens braucht Straßenkunst mehr Mut, weil jeder zuschauen kann. Zweitens ist sie für alle zugänglich, nicht nur für Leute mit Eintrittskarte. Natürlich ist sie flüchtig, aber das macht sie nicht weniger wertvoll.",
    "modele_fr": "Je trouve cette opinion fausse. Premièrement, l'art de rue demande plus de courage, parce que tout le monde peut regarder. Deuxièmement, il est accessible à tous, pas seulement à ceux qui ont un billet. Bien sûr, il est éphémère, mais cela ne le rend pas moins précieux.",
    "expressions": [["Erstens … zweitens …", "Premièrement … deuxièmement …"],
                    ["Ich finde diese Meinung falsch.", "Je trouve cette opinion fausse."],
                    ["das macht sie nicht weniger wertvoll", "cela ne la rend pas moins précieuse"]]},
   {"titre": "Teil 3 — Gemeinsam eine Ausstellung planen",
    "consigne_fr": "Avec un partenaire : choisissez un thème, un lieu et une date pour une petite exposition.",
    "modele_de": "Partner: Welches Thema nehmen wir? — Sie: Wie wäre es mit „Alltag in unserer Stadt“? — Partner: Gute Idee. Und wo? — Sie: In der Bibliothek, das ist kostenlos. Wollen wir den ersten Juni nehmen?",
    "modele_fr": "Partenaire : quel thème prenons-nous ? — Vous : que dirais-tu de « Le quotidien dans notre ville » ? — Partenaire : bonne idée. Et où ? — Vous : à la bibliothèque, c'est gratuit. Prenons-nous le premier juin ?",
    "expressions": [["Wie wäre es mit …?", "Que dirais-tu de … ?"],
                    ["Wollen wir … nehmen?", "Prenons-nous … ?"],
                    ["Das ist kostenlos.", "C'est gratuit."]]},
 ],
 "critere_auto_evaluation": [
   "J'ai décrit une image dans un ordre spatial clair.",
   "J'ai employé au moins quatre adjectifs correctement déclinés.",
   "J'ai argumenté avec erstens / zweitens.",
   "J'ai proposé un thème, un lieu et une date.",
   "J'ai réagi à mon partenaire au moins deux fois.",
 ],
}]}})


# ==========================================================================
# Module 10
# ==========================================================================
COMPETENCES.update({"m10": {

"lesen": [{
 "cle": "m10-lesen-01",
 "titre_de": "Die Hausordnung im Streit",
 "titre_fr": "Le règlement de copropriété en procès",
 "niveau": "B1", "minutes": 15,
 "consigne_fr": "Lisez le texte, puis répondez. Repérez les formes passives : elles indiquent qui décide, pas qui agit.",
 "texte": [{"titre": "Die Hausordnung im Streit", "paragraphes": [
   ("Im Haus Nummer sieben gibt es seit Jahren Streit. In der Hausordnung "
    "steht, dass der Innenhof zwischen zweiundzwanzig und sieben Uhr nicht "
    "benutzt werden darf. Trotzdem wird dort jeden Sommer bis Mitternacht "
    "gegrillt — von einer Gruppe junger Familien, die im Erdgeschoss wohnen."),
   ("Die älteren Bewohner beschweren sich über Lärm und Rauch. „Wir werden "
    "nicht gefragt“, sagt Frau Kessler, die seit dreißig Jahren im Haus "
    "lebt. „Es wird einfach gemacht.“ Die Familien antworten, dass der Hof "
    "der einzige Ort im Haus ist, an dem Kinder spielen können: „Unsere "
    "Wohnungen sind zu klein. Wo sollen wir denn hin?“"),
   ("Im Frühling wurde eine Versammlung organisiert. Nach zwei Stunden wurde "
    "ein Kompromiss gefunden: Gegrillt werden darf dienstags und samstags, "
    "aber nur bis einundzwanzig Uhr, und ein Grillplatz wird fest "
    "eingerichtet. „Am Anfang war ich dagegen“, sagt Frau Kessler. „Aber es "
    "ist besser als der alte Streit.“"),
 ]}],
 "vocabulaire_aide": [
   ["die Hausordnung", "le règlement de l'immeuble"],
   ["der Innenhof", "la cour intérieure"],
   ["sich beschweren über", "se plaindre de"],
   ["der Kompromiss", "le compromis"],
   ["einrichten", "aménager"],
   ["die Versammlung", "l'assemblée"],
 ],
 "questions": [
   {"q": "Que dit le règlement à propos de la cour ?",
    "type": "qcm", "choix": ["Elle est interdite la nuit", "Elle ne peut pas être utilisée entre 22 h et 7 h", "Elle appartient au rez-de-chaussée"],
    "bonne": 1, "explication": "« zwischen zweiundzwanzig und sieben Uhr nicht benutzt werden darf »."},
   {"q": "De quoi se plaignent les anciens habitants ?",
    "type": "qcm", "choix": ["Du bruit et de la fumée", "De la propreté", "Du manque de places de parking"],
    "bonne": 0, "explication": "« Die älteren Bewohner beschweren sich über Lärm und Rauch »."},
   {"q": "Quel argument avancent les familles ?",
    "type": "qcm", "choix": ["Leurs appartements sont trop petits", "Elles payent plus de charges", "Les anciens font aussi du bruit"],
    "bonne": 0, "explication": "« Unsere Wohnungen sind zu klein »."},
   {"q": "Quelle solution a été trouvée ?",
    "type": "qcm", "choix": ["Interdire définitivement les grillades", "Deux jours par semaine, jusqu'à 21 h, avec un emplacement fixe", "Déplacer les familles"],
    "bonne": 1, "explication": "« dienstags und samstags, aber nur bis einundzwanzig Uhr … ein Grillplatz wird fest eingerichtet »."},
   {"q": "Quel est l'avis final de Frau Kessler ?",
    "type": "qcm", "choix": ["Elle refuse toujours", "Elle accepte : c'est mieux que l'ancien conflit", "Elle déménage"],
    "bonne": 1, "explication": "« es ist besser als der alte Streit »."},
 ]}],

"hoeren": [{
 "cle": "m10-hoeren-01",
 "titre_de": "Im Bürgerbüro",
 "titre_fr": "Au bureau municipal",
 "niveau": "B1", "minutes": 12,
 "consigne_fr": "Lisez le dialogue à deux voix, puis répondez.",
 "transcription": [
   ["Beamtin", "Guten Tag. Was kann ich für Sie tun?"],
   ["Bürger", "Ich möchte meinen Wohnsitz anmelden. Hier ist mein Mietvertrag."],
   ["Beamtin", "Danke. Ihr Personalausweis bitte auch. — Sie wohnen also ab dem ersten August in der Gartenstraße?"],
   ["Bürger", "Genau. Muss ich noch etwas ausfüllen?"],
   ["Beamtin", "Ja, dieses Formular. Es muss unterschrieben werden und bis Freitag abgegeben."],
   ["Bürger", "Bekomme ich sofort eine Bestätigung?"],
   ["Beamtin", "Die Anmeldung wird direkt im System gespeichert. Eine Bestätigung kann aber erst morgen abgeholt werden."],
   ["Bürger", "Das reicht. Danke schön."],
 ],
 "questions": [
   {"q": "Que veut faire le citoyen ?",
    "type": "qcm", "choix": ["Enregistrer son domicile", "Déclarer un changement de travail", "Demander un passeport"],
    "bonne": 0, "explication": "« meinen Wohnsitz anmelden »."},
   {"q": "Quand le citoyen emménage-t-il ?",
    "type": "qcm", "choix": ["Le premier août", "Le premier juillet", "Le premier septembre"],
    "bonne": 0, "explication": "« ab dem ersten August »."},
   {"q": "Que doit-il faire du formulaire ?",
    "type": "qcm", "choix": ["Le signer et le rendre avant vendredi", "Le poster à la mairie", "Le garder pour lui"],
    "bonne": 0, "explication": "« Es muss unterschrieben werden und bis Freitag abgegeben »."},
   {"q": "Quand pourra-t-il obtenir la confirmation ?",
    "type": "qcm", "choix": ["Immédiatement", "Le lendemain", "La semaine suivante"],
    "bonne": 1, "explication": "« eine Bestätigung kann aber erst morgen abgeholt werden »."},
 ]}],

"schreiben": [{
 "cle": "m10-schreiben-01",
 "titre_de": "Ein Beschwerdebrief an die Hausverwaltung",
 "titre_fr": "Une lettre de réclamation à la gérance",
 "niveau": "B1", "minutes": 30,
 "longueur": "90 à 110 mots",
 "consigne_fr": ("Écrivez à la gérance de votre immeuble pour signaler un "
                 "problème. Employez **le passif** au moins trois fois et "
                 "**une proposition subordonnée** introduite par weil."),
 "points_obligatoires": [
   "Le problème et depuis quand.",
   "Ce qui a déjà été fait.",
   "Ce que vous demandez.",
   "Un délai et une conséquence.",
 ],
 "modele_de": ["Sehr geehrte Damen und Herren,\n\nseit dem zwanzigsten September wird der Aufzug im Haus nicht mehr repariert. Das Geräusch im dritten Stock wird von allen Bewohnern gehört, aber niemand hat bis jetzt etwas unternommen.\n\nIch habe zweimal im Büro angerufen und einmal eine E-Mail geschickt. Leider wurde bisher keine Antwort gegeben. Da ältere Menschen im Haus wohnen, wird die Situation bald gefährlich.\n\nIch bitte Sie deshalb, eine Fachfirma zu schicken. Wenn bis Ende des Monats nichts gemacht wird, werde ich mich an die Mietervereinigung wenden müssen.\n\nMit freundlichen Grüßen\nTovo R."],
 "modele_fr": ["Madame, Monsieur,\n\nDepuis le vingt septembre, l'ascenseur de l'immeuble n'est plus réparé. Le bruit au troisième étage est entendu par tous les habitants, mais jusqu'ici personne n'a rien entrepris.\n\nJ'ai appelé deux fois au bureau et envoyé un courriel. Malheureusement, aucune réponse n'a été donnée jusqu'à présent. Comme des personnes âgées habitent l'immeuble, la situation deviendra bientôt dangereuse.\n\nJe vous prie donc d'envoyer une entreprise spécialisée. Si rien n'est fait d'ici la fin du mois, je devrai m'adresser à l'association des locataires.\n\nCordialement,\nTovo R."],
 "grille": [
   {"critere": "Contenu", "points": 5, "attendu": "les quatre points, avec dates et faits vérifiables."},
   {"critere": "Structure", "points": 5, "attendu": "formule d'appel, description, historique, demande, délai, clôture."},
   {"critere": "Grammaire", "points": 5, "attendu": "trois passifs corrects (dont un avec modal), weil avec verbe final."},
   {"critere": "Registre", "points": 5, "attendu": "ferme mais courtois, pas de menace agressive, formules administratives exactes."},
 ],
 "barreme_fr": "20 points. Réussite à **12/20**. Un courrier à la gérance reste formel : le tutoiement ou les cris font perdre tous les points de registre.",
}],

"sprechen": [{
 "cle": "m10-sprechen-01",
 "titre_de": "Zusammenleben und Regeln",
 "titre_fr": "Vivre ensemble et règles",
 "niveau": "B1", "minutes": 16,
 "consigne_fr": "Trois tâches orales, à voix haute.",
 "taches": [
   {"titre": "Teil 1 — Eine Beschwerde formulieren",
    "consigne_fr": "Formulez poliment une réclamation concernant le bruit des voisins, en trois phrases.",
    "modele_de": "Guten Tag, ich wohne im zweiten Stock. Seit zwei Wochen wird jeden Abend bis Mitternacht Musik gehört, und ich kann nicht schlafen. Könnten wir eine Lösung finden, zum Beispiel einen gemeinsamen Termin?",
    "modele_fr": "Bonjour, j'habite au deuxième étage. Depuis deux semaines, on écoute de la musique chaque soir jusqu'à minuit, et je ne peux pas dormir. Pourrions-nous trouver une solution, par exemple un rendez-vous commun ?",
    "expressions": [["Seit zwei Wochen wird …", "Depuis deux semaines, il est …"],
                    ["Ich kann nicht schlafen.", "Je ne peux pas dormir."],
                    ["Könnten wir … finden?", "Pourrions-nous trouver … ?"]]},
   {"titre": "Teil 2 — Einen Kompromiss vorschlagen",
    "consigne_fr": "Proposez un compromis entre deux voisins qui ne sont pas d'accord sur l'usage de la cour.",
    "modele_de": "Ich verstehe beide Seiten. Mein Vorschlag wäre: Die Kinder können bis zwanzig Uhr spielen, danach wird nicht mehr gegrillt. So wird niemand benachteiligt, und die Regel wird von allen akzeptiert.",
    "modele_fr": "Je comprends les deux parties. Ma proposition serait : les enfants peuvent jouer jusqu'à vingt heures, ensuite on ne fait plus de grillades. Ainsi personne n'est lésé, et la règle sera acceptée par tous.",
    "expressions": [["Ich verstehe beide Seiten.", "Je comprends les deux parties."],
                    ["Mein Vorschlag wäre: …", "Ma proposition serait : …"],
                    ["So wird niemand benachteiligt.", "Ainsi personne n'est lésé."]]},
   {"titre": "Teil 3 — Über Regeln diskutieren",
    "consigne_fr": "Répondez : Sind Regeln im Haus notwendig ? Donnez deux raisons et une exception.",
    "modele_de": "Ja, Regeln sind notwendig, weil viele Menschen auf kleinem Raum wohnen. Ohne Regeln wird schnell gestritten. Aber es muss auch Ausnahmen geben: Bei einem Fest darf man schon mal länger feiern — wenn man vorher informiert.",
    "modele_fr": "Oui, les règles sont nécessaires, parce que beaucoup de gens vivent dans un petit espace. Sans règles, les disputes arrivent vite. Mais il doit aussi y avoir des exceptions : lors d'une fête, on peut célébrer plus longtemps — si on prévient avant.",
    "expressions": [["Regeln sind notwendig, weil …", "Les règles sont nécessaires, parce que …"],
                    ["Ohne Regeln wird …", "Sans règles, il est …"],
                    ["Es muss auch Ausnahmen geben.", "Il doit aussi y avoir des exceptions."]]},
 ],
 "critere_auto_evaluation": [
   "J'ai employé le passif au moins deux fois.",
   "J'ai proposé un compromis concret avec des horaires.",
   "J'ai écouté les deux parties sans prendre parti tout de suite.",
   "J'ai employé des formules de politesse (Könnten wir …).",
   "J'ai tenu 60 secondes par tâche.",
 ],
}]}})


# ==========================================================================
# Module 11
# ==========================================================================
COMPETENCES.update({"m11": {

"lesen": [{
 "cle": "m11-lesen-01",
 "titre_de": "Zurück aufs Land?",
 "titre_fr": "Retour à la campagne ?",
 "niveau": "B1", "minutes": 16,
 "consigne_fr": "Lisez le texte, puis répondez. Repérez les pronoms : seine, solche, irgendwann désignent quelque chose déjà nommé.",
 "texte": [{"titre": "Zurück aufs Land?", "paragraphes": [
   ("Immer mehr junge Familien verlassen die großen Städte und ziehen in "
    "kleine Dörfer. Die Gründe sind ähnlich: Die Mieten in der Stadt sind "
    "zu hoch, und die Wohnungen sind zu klein. Auf dem Land bekommt man für "
    "dasselbe Geld ein Haus mit Garten. „Das war unser Traum“, sagt Miora, "
    "die vor zwei Jahren mit ihrem Mann und zwei Kindern gezogen ist."),
   ("Der Alltag ist aber nicht immer einfach. „In der Stadt hatte ich alles "
    "in fünf Minuten: Arzt, Schule, Supermarkt. Jetzt brauche ich ein Auto, "
    "und das haben wir uns eigentlich nicht leisten wollen.“ Ihre Arbeit hat "
    "sie behalten, aber sie arbeitet jetzt von zu Hause. „Ohne Internet wäre "
    "das nicht möglich.“"),
   ("Was ihr gefällt, ist etwas anderes: „Die Kinder spielen draußen, und ich "
    "weiß, wo sie sind. In der Stadt hätte ich ständig Angst.“ Und die "
    "Nachbarn? „Am Anfang waren sie vorsichtig, weil wir Fremde waren. Heute "
    "bringt uns jemand jede Woche Eier aus seinem Garten.“"),
   ("Würde sie zurückgehen? „Irgendwann vielleicht, wenn die Kinder größer "
    "sind. Aber jetzt würde ich nicht tauschen.“"),
 ]}],
 "vocabulaire_aide": [
   ["das Dorf", "le village"],
   ["die Miete", "le loyer"],
   ["sich leisten", "se permettre (financièrement)"],
   ["vorsichtig", "prudent, réservé"],
   ["tauschen", "échanger"],
 ],
 "questions": [
   {"q": "Pourquoi les familles quittent-elles les grandes villes ?",
    "type": "qcm", "choix": ["Parce que les loyers sont trop élevés", "Parce que les écoles sont mauvaises", "Parce qu'il n'y a pas de travail"],
    "bonne": 0, "explication": "« Die Mieten in der Stadt sind zu hoch »."},
   {"q": "Quel problème pratique Miora rencontre-t-elle ?",
    "type": "qcm", "choix": ["Elle doit avoir une voiture", "Elle n'a pas de médecin", "Elle ne trouve pas de travail"],
    "bonne": 0, "explication": "« Jetzt brauche ich ein Auto, und das haben wir uns eigentlich nicht leisten wollen »."},
   {"q": "Comment travaille-t-elle maintenant ?",
    "type": "qcm", "choix": ["Elle a changé de métier", "Elle travaille depuis chez elle", "Elle a arrêté de travailler"],
    "bonne": 1, "explication": "« sie arbeitet jetzt von zu Hause … Ohne Internet wäre das nicht möglich »."},
   {"q": "Quel est le principal avantage pour elle ?",
    "type": "qcm", "choix": ["Le calme", "La sécurité des enfants dehors", "Le prix du terrain"],
    "bonne": 1, "explication": "« Die Kinder spielen draußen, und ich weiß, wo sie sind »."},
   {"q": "Que fait un voisin chaque semaine ?",
    "type": "qcm", "choix": ["Il apporte des œufs de son jardin", "Il garde les enfants", "Il prête sa voiture"],
    "bonne": 0, "explication": "« bringt uns jemand jede Woche Eier aus seinem Garten »."},
 ]}],

"hoeren": [{
 "cle": "m11-hoeren-01",
 "titre_de": "Ein Gespräch über eine Stadt",
 "titre_fr": "Une conversation sur une ville",
 "niveau": "B1", "minutes": 12,
 "consigne_fr": "Lisez le dialogue à deux voix, puis répondez.",
 "transcription": [
   ["Fara", "Du warst in Freiburg? Wie war's?"],
   ["Tobias", "Gut. Es ist eine Stadt, die klein ist, aber sehr lebendig."],
   ["Fara", "Was hat dir am besten gefallen?"],
   ["Tobias", "Die Straßenbahn. Es gibt irgendwelche alten Wagen, die noch fahren. Man kann überall hinkommen, ohne Auto."],
   ["Fara", "Und das Wetter?"],
   ["Tobias", "Ich hatte Glück. Aber jemand hat mir gesagt, dass es dort oft regnet. Solche Städte gefallen mir trotzdem."],
   ["Fara", "Würdest du dort wohnen?"],
   ["Tobias", "Irgendwann ja, vielleicht. Aber die Mieten sind hoch, und ich hätte dort keinen Job."],
 ],
 "questions": [
   {"q": "Comment Tobias décrit-il la ville ?",
    "type": "qcm", "choix": ["Petite mais très vivante", "Grande et calme", "Belle mais triste"],
    "bonne": 0, "explication": "« eine Stadt, die klein ist, aber sehr lebendig »."},
   {"q": "Qu'est-ce qui lui a le plus plu ?",
    "type": "qcm", "choix": ["Les vieux tramways", "Les musées", "La cuisine"],
    "bonne": 0, "explication": "« Es gibt irgendwelche alten Wagen, die noch fahren »."},
   {"q": "Quel défaut mentionne-t-il ?",
    "type": "qcm", "choix": ["La pluie fréquente", "Le bruit", "Les transports chers"],
    "bonne": 0, "explication": "« dass es dort oft regnet »."},
   {"q": "Pourquoi n'irait-il pas y habiter tout de suite ?",
    "type": "qcm", "choix": ["Les loyers sont élevés et il n'y aurait pas d'emploi", "La ville est trop petite", "Il ne parle pas l'allemand"],
    "bonne": 0, "explication": "« die Mieten sind hoch, und ich hätte dort keinen Job »."},
 ]}],

"schreiben": [{
 "cle": "m11-schreiben-01",
 "titre_de": "Stadt oder Land?",
 "titre_fr": "Ville ou campagne ?",
 "niveau": "B1", "minutes": 30,
 "longueur": "90 à 110 mots",
 "consigne_fr": ("Comparez la vie en ville et à la campagne. Employez **deux "
                 "pronoms possessifs** (meiner, seiner…), **un tel/solche** et "
                 "**un comparatif** avec als."),
 "points_obligatoires": [
   "Deux avantages de la ville.",
   "Deux avantages de la campagne.",
   "Votre choix personnel.",
   "Une concession avec allerdings ou aber.",
   "Une phrase qui propose de trancher (Ich würde vorschlagen, dass …).",
 ],
 "modele_de": ["Ich habe in beiden gewohnt, und ich kenne die Unterschiede.\n\nIn der Stadt gibt es mehr Arbeitsplätze, und die Wege sind kürzer. Meine Wohnung dort war kleiner als diese, aber ich brauchte kein Auto. Auf dem Land ist es ruhiger, und solche Orte sind besser für Familien mit Kindern. Allerdings gibt es weniger Ärzte und weniger Busse.\n\nIch würde trotzdem die Stadt wählen, weil ich Leute um mich brauche. Meine Schwester sieht das anders: Ihre Entscheidung ist das Dorf."],
 "modele_fr": ["J'ai habité dans les deux, et je connais les différences.\n\nEn ville, il y a plus d'emplois, et les trajets sont plus courts. Mon appartement là-bas était plus petit que celui-ci, mais je n'avais pas besoin de voiture. À la campagne, c'est plus calme, et de tels endroits sont meilleurs pour les familles avec enfants. Toutefois, il y a moins de médecins et moins de bus.\n\nJe choisirais quand même la ville, parce que j'ai besoin de gens autour de moi. Ma sœur voit les choses autrement : sa décision, c'est le village."],
 "grille": [
   {"critere": "Contenu", "points": 5, "attendu": "quatre avantages distincts, un choix personnel motivé."},
   {"critere": "Structure", "points": 5, "attendu": "comparaison organisée en deux blocs, puis choix personnel."},
   {"critere": "Grammaire", "points": 5, "attendu": "deux possessifs pronoms, solche correct, comparatif avec als."},
   {"critere": "Nuance", "points": 5, "attendu": "concessions (allerdings, trotzdem), pas de caricature d'un côté."},
 ],
 "barreme_fr": "20 points. Réussite à **12/20**. Un texte qui ne donne que des avantages d'un côté paraît non argumenté.",
}],

"sprechen": [{
 "cle": "m11-sprechen-01",
 "titre_de": "Stadt, Land, Fluss",
 "titre_fr": "Ville, campagne, rivière",
 "niveau": "B1", "minutes": 16,
 "consigne_fr": "Trois tâches orales, à voix haute.",
 "taches": [
   {"titre": "Teil 1 — Meinen Wohnort beschreiben",
    "consigne_fr": "Décrivez votre lieu de vie en 60 secondes : ce que vous aimez, ce qui manque.",
    "modele_de": "Ich wohne in einem Viertel am Rand der Stadt. Es ist ruhig, und es gibt viele kleine Läden. Was mir fehlt, ist ein Park — solche Orte gibt es hier nur wenige. Meine Nachbarn kenne ich kaum, aber das stört mich nicht.",
    "modele_fr": "J'habite dans un quartier en bordure de la ville. C'est calme, et il y a beaucoup de petits commerces. Ce qui me manque, c'est un parc — il y en a peu ici. Je connais à peine mes voisins, mais cela ne me dérange pas.",
    "expressions": [["Ich wohne in …", "J'habite à …"],
                    ["Was mir fehlt, ist …", "Ce qui me manque, c'est …"],
                    ["solche Orte", "de tels endroits"]]},
   {"titre": "Teil 2 — Vor- und Nachteile abwägen",
    "consigne_fr": "Donnez deux avantages et un inconvénient de la vie à la campagne.",
    "modele_de": "Auf dem Land ist es billiger, und man hat mehr Platz. Außerdem sind die Leute offener — das ist jedenfalls meine Erfahrung. Allerdings muss man ein Auto haben, und ohne Internet kann man nicht arbeiten.",
    "modele_fr": "À la campagne, c'est moins cher, et on a plus d'espace. En plus, les gens sont plus ouverts — c'est en tout cas mon expérience. Toutefois, il faut avoir une voiture, et sans internet on ne peut pas travailler.",
    "expressions": [["Auf dem Land ist es billiger", "À la campagne, c'est moins cher"],
                    ["jedenfalls meine Erfahrung", "en tout cas mon expérience"],
                    ["Allerdings muss man …", "Toutefois, il faut …"]]},
   {"titre": "Teil 3 — Eine Entscheidung verteidigen",
    "consigne_fr": "Votre partenaire préfère la ville, vous la campagne. Défendez votre choix en trois arguments.",
    "modele_de": "Ich verstehe deine Argumente, aber meiner Meinung nach zählt Gesundheit mehr als Karriere. Bei uns gibt es frische Luft und keinen Lärm. Außerdem hätte ich dort ein Haus statt einer Wohnung — und das zu einem niedrigeren Preis.",
    "modele_fr": "Je comprends tes arguments, mais selon moi la santé compte plus que la carrière. Chez nous, il y a de l'air frais et pas de bruit. En plus, j'y aurais une maison au lieu d'un appartement — et à un prix plus bas.",
    "expressions": [["meiner Meinung nach", "selon moi"],
                    ["zählt mehr als", "compte plus que"],
                    ["Außerdem hätte ich …", "En plus, j'aurais …"]]},
 ],
 "critere_auto_evaluation": [
   "J'ai donné un avantage ET un inconvénient.",
   "J'ai employé un pronom possessif (meiner, deiner).",
   "J'ai utilisé solche correctement.",
   "J'ai comparé avec als.",
   "J'ai défendu mon choix sans mépriser celui du partenaire.",
 ],
}]}})


# ==========================================================================
# Module 12
# ==========================================================================
COMPETENCES.update({"m12": {

"lesen": [{
 "cle": "m12-lesen-01",
 "titre_de": "Je weniger, desto freier",
 "titre_fr": "Moins on a, plus on est libre",
 "niveau": "B1", "minutes": 16,
 "consigne_fr": "Lisez le texte, puis répondez. Repérez les comparaisons : elles structurent tout le raisonnement.",
 "texte": [{"titre": "Je weniger, desto freier", "paragraphes": [
   ("Als Hery dreißig war, verdiente er gut und gab fast alles aus. „Je mehr "
    "ich hatte, desto mehr wollte ich. Ich habe Dinge gekauft, die ich nie "
    "benutzt habe“, sagt er heute. Der Wendepunkt kam, als er seinen Job "
    "verlor: Mit einem hohen Gehalt war auch eine hohe Miete verbunden."),
   ("Er begann, seine Ausgaben aufzuschreiben. Nach drei Monaten sah er, "
    "dass zwei Drittel seines Geldes für Dinge ausging, die ihm nicht "
    "wichtig waren: ein großes Auto, Abonnements, Restaurantbesuche. „Ich "
    "habe nicht weniger verdient. Ich habe nur anders ausgegeben.“"),
   ("Heute arbeitet Hery vier Tage pro Woche. „Der fünfte Tag ist mein. Je "
    "weniger Geld ich brauche, desto freier bin ich.“ Seine Wohnung ist "
    "kleiner als die alte, sein Auto hat er verkauft. „Was ich gewonnen "
    "habe, ist Zeit — und die kann man nicht kaufen.“"),
   ("Ist er glücklicher? „Nicht immer glücklicher, aber ruhiger. Ich weiß "
    "jetzt, was ich brauche und was mir nur verkauft wurde.“"),
 ]}],
 "vocabulaire_aide": [
   ["verdienen", "gagner (de l'argent)"],
   ["ausgeben", "dépenser"],
   ["die Ausgabe", "la dépense"],
   ["der Wendepunkt", "le tournant"],
   ["das Abonnement", "l'abonnement"],
   ["verkaufen", "vendre"],
 ],
 "questions": [
   {"q": "Comment Hery dépensait-il son argent à trente ans ?",
    "type": "qcm", "choix": ["Il économisait tout", "Il dépensait presque tout", "Il donnait tout à sa famille"],
    "bonne": 1, "explication": "« verdiente er gut und gab fast alles aus »."},
   {"q": "Quel événement a marqué le tournant ?",
    "type": "qcm", "choix": ["Il a perdu son emploi", "Il s'est marié", "Il a hérité"],
    "bonne": 0, "explication": "« Der Wendepunkt kam, als er seinen Job verlor »."},
   {"q": "Que découvre-t-il en notant ses dépenses ?",
    "type": "qcm", "choix": ["Qu'il gagnait trop peu", "Que deux tiers de son argent partait en choses sans importance", "Qu'il payait trop d'impôts"],
    "bonne": 1, "explication": "« dass zwei Drittel seines Geldes für Dinge ausging … die ihm nicht wichtig waren »."},
   {"q": "Combien de jours travaille-t-il aujourd'hui ?",
    "type": "qcm", "choix": ["Trois", "Quatre", "Cinq"],
    "bonne": 1, "explication": "« Heute arbeitet Hery vier Tage pro Woche »."},
   {"q": "Quel est son équilibre aujourd'hui ?",
    "type": "qcm", "choix": ["Plus riche et plus heureux", "Plus calme, avec moins d'argent", "Aussi stressé qu'avant"],
    "bonne": 1, "explication": "« Nicht immer glücklicher, aber ruhiger »."},
 ]}],

"hoeren": [{
 "cle": "m12-hoeren-01",
 "titre_de": "Ein Gespräch über Geld",
 "titre_fr": "Une conversation sur l'argent",
 "niveau": "B1", "minutes": 12,
 "consigne_fr": "Lisez le dialogue à deux voix, puis répondez.",
 "transcription": [
   ["Naina", "Du siehst müde aus. Wieder Überstunden?"],
   ["Faly", "Ja. Ich arbeite mehr, weil ich mehr verdienen will."],
   ["Naina", "Und hilft das?"],
   ["Faly", "Ehrlich? Je mehr ich verdiene, desto mehr gebe ich aus. Ich glaube, ich brauche gar nicht so viel."],
   ["Naina", "Dann reduzier die Stunden."],
   ["Faly", "Das klingt einfach. Aber ich habe Angst, dass ich dann weniger wert bin."],
   ["Naina", "Weniger wert als was? Dein Wert hängt nicht von deinem Gehalt ab."],
   ["Faly", "Vielleicht hast du recht. Ich möchte irgendwann weniger arbeiten und mehr lesen."],
 ],
 "questions": [
   {"q": "Pourquoi Faly fait-il des heures supplémentaires ?",
    "type": "qcm", "choix": ["Pour gagner plus", "Parce qu'il adore son travail", "Parce que son chef l'oblige"],
    "bonne": 0, "explication": "« weil ich mehr verdienen will »."},
   {"q": "Que constate-t-il ?",
    "type": "qcm", "choix": ["Qu'il épargne bien", "Qu'il dépense autant qu'il gagne en plus", "Qu'il gagne moins qu'avant"],
    "bonne": 1, "explication": "« Je mehr ich verdiene, desto mehr gebe ich aus »."},
   {"q": "Que craint-il s'il réduit ses heures ?",
    "type": "qcm", "choix": ["De perdre son poste", "De valoir moins", "De s'ennuyer"],
    "bonne": 1, "explication": "« dass ich dann weniger wert bin »."},
   {"q": "Que veut-il faire plus tard ?",
    "type": "qcm", "choix": ["Travailler moins et lire plus", "Changer de métier", "Ouvrir un commerce"],
    "bonne": 0, "explication": "« weniger arbeiten und mehr lesen »."},
 ]}],

"schreiben": [{
 "cle": "m12-schreiben-01",
 "titre_de": "Geld und Glück",
 "titre_fr": "Argent et bonheur",
 "niveau": "B1", "minutes": 35,
 "longueur": "90 à 110 mots",
 "consigne_fr": ("Écrivez un texte argumenté sur le rapport entre argent et "
                 "bonheur. Employez **je … desto** au moins une fois, **un "
                 "participe II adjectivé** et **un subjonctif II**."),
 "points_obligatoires": [
   "Votre thèse en une phrase.",
   "Un argument avec un exemple concret.",
   "Une objection que vous reconnaissez.",
   "Votre conclusion personnelle.",
 ],
 "modele_de": ["Meiner Meinung nach macht Geld allein nicht glücklich, aber es beruhigt.\n\nJe mehr man verdient, desto mehr Möglichkeiten hat man — und das ist nicht dasselbe wie Glück. Ein gut bezahlter Job gibt Sicherheit, aber er kostet oft Zeit. Ich kenne Leute mit einem hohen Einkommen, die keine freie Stunde haben.\n\nNatürlich wäre es unrealistisch zu sagen, dass Geld keine Rolle spielt. Ohne Geld entstehen Sorgen, die niemand ignorieren kann.\n\nIch würde trotzdem sagen: Ein mittleres Einkommen und viel Zeit sind besser als ein hohes Einkommen und keine Zeit."],
 "modele_fr": ["Selon moi, l'argent seul ne rend pas heureux, mais il rassure.\n\nPlus on gagne, plus on a de possibilités — et ce n'est pas la même chose que le bonheur. Un emploi bien payé donne de la sécurité, mais il coûte souvent du temps. Je connais des gens avec un revenu élevé qui n'ont pas une heure libre.\n\nBien sûr, il serait irréaliste de dire que l'argent ne joue aucun rôle. Sans argent naissent des soucis que personne ne peut ignorer.\n\nJe dirais tout de même : un revenu moyen et beaucoup de temps valent mieux qu'un revenu élevé et pas de temps."],
 "grille": [
   {"critere": "Contenu", "points": 5, "attendu": "thèse, argument avec exemple, objection reconnue, conclusion claire."},
   {"critere": "Structure", "points": 5, "attendu": "quatre paragraphes correspondant aux quatre points imposés."},
   {"critere": "Grammaire", "points": 5, "attendu": "je … desto bien formé, participe II adjectivé décliné, un subjonctif II."},
   {"critere": "Argumentation", "points": 5, "attendu": "prise de position assumée, concession réelle, pas de lieux communs seuls."},
 ],
 "barreme_fr": "20 points. Réussite à **12/20**. Un texte argumenté sans objection paraît moins solide qu'un texte qui reconnaît la nuance.",
}],

"sprechen": [{
 "cle": "m12-sprechen-01",
 "titre_de": "Geld regiert die Welt?",
 "titre_fr": "L'argent gouverne le monde ?",
 "niveau": "B1", "minutes": 18,
 "consigne_fr": "Trois tâches orales, à voix haute, avec un chronomètre.",
 "taches": [
   {"titre": "Teil 1 — Meine Meinung vertreten",
    "consigne_fr": "Répondez à l'affirmation : « Geld regiert die Welt. » Deux arguments, un exemple personnel.",
    "modele_de": "Ich würde sagen: teilweise. Geld bestimmt viele Entscheidungen, aber nicht alle. In meiner Familie gibt es Leute, die wenig verdienen und trotzdem zufrieden sind. Je mehr man nur an Geld denkt, desto mehr verliert man die anderen Dinge aus den Augen.",
    "modele_fr": "Je dirais : en partie. L'argent détermine beaucoup de décisions, mais pas toutes. Dans ma famille, il y a des gens qui gagnent peu et qui sont pourtant satisfaits. Plus on ne pense qu'à l'argent, plus on perd de vue les autres choses.",
    "expressions": [["Ich würde sagen: teilweise.", "Je dirais : en partie."],
                    ["Je mehr …, desto mehr …", "Plus …, plus …"],
                    ["aus den Augen verlieren", "perdre de vue"]]},
   {"titre": "Teil 2 — Ein Schaubild beschreiben",
    "consigne_fr": "Décrivez en 60 secondes un graphique imaginaire : les dépenses d'un foyer. Utilisez les pourcentages.",
    "modele_de": "Das Schaubild zeigt die Ausgaben einer Familie. Fast die Hälfte, nämlich 45 Prozent, geht für die Miete weg. Zwanzig Prozent werden für Lebensmittel ausgegeben, und nur acht Prozent bleiben für Freizeit. Die gestiegenen Mieten sind also das größte Problem.",
    "modele_fr": "Le graphique montre les dépenses d'une famille. Presque la moitié, à savoir 45 pour cent, part dans le loyer. Vingt pour cent sont consacrés à l'alimentation, et seulement huit pour cent restent pour les loisirs. Les loyers en hausse sont donc le plus gros problème.",
    "expressions": [["Das Schaubild zeigt …", "Le graphique montre …"],
                    ["nämlich 45 Prozent", "à savoir 45 pour cent"],
                    ["Die gestiegenen Mieten", "Les loyers en hausse"]]},
   {"titre": "Teil 3 — Gemeinsam ein Budget planen",
    "consigne_fr": "Avec un partenaire : planifiez un budget pour un voyage de trois jours. Négociez le transport et le logement.",
    "modele_de": "Partner: Wie viel wollen wir ausgeben? — Sie: Höchstens zweihundert Euro pro Person. — Partner: Dann wird ein Hotel schwierig. — Sie: Ich würde eine Ferienwohnung vorschlagen, die ist billiger. Wollen wir zuerst den Zug buchen?",
    "modele_fr": "Partenaire : combien voulons-nous dépenser ? — Vous : deux cents euros par personne au maximum. — Partenaire : alors un hôtel sera difficile. — Vous : je proposerais un appartement de vacances, c'est moins cher. Réservons d'abord le train ?",
    "expressions": [["Höchstens … Euro", "Au maximum … euros"],
                    ["Ich würde … vorschlagen", "Je proposerais …"],
                    ["Wollen wir zuerst …?", "Réservons d'abord … ?"]]},
   {"titre": "Teil 4 — Ein Bankgespräch führen",
    "consigne_fr": "À deux : l'un est client, l'autre employé de banque. Le client veut ouvrir un compte et demander un crédit. Employez les formules de la leçon Bankgespräche.",
    "modele_de": "Kunde: Guten Tag, ich möchte gern ein Konto eröffnen. Wie hoch sind die Gebühren? — Bank: Das Konto kostet monatlich vier Euro. — Kunde: Und wenn ich einen Kredit brauche? — Bank: Wie schnell könnten Sie zurückzahlen? — Kunde: Ich könnte monatlich zweihundert Euro zurückzahlen. — Bank: Dann betragen die Zinsen vier Prozent.",
    "modele_fr": "Client : Bonjour, je voudrais ouvrir un compte. Quels sont les frais ? — Banque : le compte coûte quatre euros par mois. — Client : et si j'ai besoin d'un crédit ? — Banque : en combien de temps pourriez-vous rembourser ? — Client : je pourrais rembourser deux cents euros par mois. — Banque : alors les intérêts s'élèvent à quatre pour cent.",
    "expressions": [["Wie hoch sind die Gebühren?", "Quels sont les frais ?"],
                    ["Ich könnte monatlich … zurückzahlen.", "Je pourrais rembourser … par mois."],
                    ["Die Zinsen betragen … Prozent.", "Les intérêts s'élèvent à … pour cent."]]},
 ],
 "critere_auto_evaluation": [
   "J'ai formulé une thèse claire en une phrase.",
   "J'ai employé je … desto correctement.",
   "J'ai cité au moins un chiffre ou un pourcentage.",
   "J'ai reconnu une objection avant de conclure.",
   "J'ai négocié au moins trois échanges avec mon partenaire.",
 ],
}]}})

