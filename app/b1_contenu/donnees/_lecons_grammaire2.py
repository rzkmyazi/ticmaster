# -*- coding: utf-8 -*-
"""Trois leçons de grammaire issues du résumé grammatical du livre (p. 155-171).

Le résumé liste les déterminants possessifs, l'interrogatif « was für ein » et
le génitif des noms propres. Ces trois points ne figuraient dans aucune leçon ;
ils sont rédigés ici, en original.
"""

def _base(cle, ordre, minutes, titre_de, titre_fr, objectifs, intro, explication,
          comparaison_fr, erreurs, exceptions, vocabulaire, familles, synonymes,
          antonymes, expressions, dialogue, resume, essentiel, exemples):
    return dict(cle=cle, ordre=ordre, minutes=minutes, titre_de=titre_de,
                titre_fr=titre_fr, objectifs=objectifs, intro=intro,
                explication=explication, comparaison_fr=comparaison_fr,
                erreurs=erreurs, exceptions=exceptions, vocabulaire=vocabulaire,
                familles=familles, synonymes=synonymes, antonymes=antonymes,
                expressions=expressions, dialogue=dialogue, resume=resume,
                essentiel=essentiel, exemples=exemples)


POSSESSIV = _base(
    "m01-l06", 6, 30,
    "Possessivartikel: mein, dein, sein, ihr",
    "Les déterminants possessifs : mon, ton, son, notre",
    ["Décliner les six personnes du possessif.",
     "Accorder le possessif avec le nom possédé, pas avec le possesseur.",
     "Éviter l'erreur d'accord entre « son » et « sa ».",
     "Employer le possessif comme pronom : meiner, deins."],
    ("Le possessif allemand se décline comme **ein/kein**. L'erreur des "
     "francophones ne porte pas sur les formes, mais sur l'accord : en "
     "allemand, le possessif s'accorde avec **la chose possédée**, jamais avec "
     "le possesseur. « Son frère » et « sa sœur » se disent pareil au "
     "départ — *sein Bruder*, *seine Schwester* — et c'est le nom qui décide."),
    [
     {"titre": "1. Le radical : six personnes",
      "texte": ("**ich** → *mein* · **du** → *dein* · **er/es** → *sein* · "
                "**sie** → *ihr* · **wir** → *unser* · **ihr** → *euer* · "
                "**sie/Sie** → *ihr/Ihr*. Le radical ne change jamais ; seule "
                "la terminaison varie.")},
     {"titre": "2. Ce qui décide : le nom possédé",
      "texte": ("*Hery liebt **seine** Schwester.* Le possesseur est Hery (un "
                "homme), mais la terminaison est *-e* parce que **Schwester** "
                "est féminin. On ne traduit donc jamais « son » mécaniquement : "
                "on regarde le nom qui suit.")},
     {"titre": "3. Les terminaisons : celles de ein/kein",
      "texte": ("Nominatif masculin/neutre : *mein, mein* (sans terminaison) · "
                "nominatif féminin et pluriel : *mein**e*** · accusatif "
                "masculin : *mein**en*** · datif : *mein**em** / mein**er*** · "
                "génitif : *mein**es** / mein**er***. Rien de nouveau : si "
                "ein/kein est su, le possessif l'est aussi.")},
     {"titre": "4. Le possessif employé seul",
      "texte": ("Quand le nom est déjà connu, le possessif devient pronom et "
                "prend une terminaison forte : *Ist das **dein** Haus? — Ja, "
                "das ist **meins**.* Au pluriel : *Sind das **eure** Plätze? — "
                "Ja, das sind **unsere**.*")},
     {"titre": "5. Les pièges de la troisième personne",
      "texte": ("*sein* renvoie à un possesseur masculin ou neutre ; *ihr* à un "
                "possesseur féminin ou à un pluriel. *Er liebt **seine** Frau* "
                "(c'est sa femme à lui) contre *Sie liebt **ihren** Mann* "
                "(c'est son mari à elle). Le radical dit **qui possède**, la "
                "terminaison dit **ce qui est possédé**.")},
    ],
    ("Le français accorde le possessif avec le possesseur (« son » pour un "
     "possesseur masculin, « sa » pour un féminin) — mais aussi avec le nom : "
     "c'est cette seconde règle que l'allemand garde. En français, « sa maison » "
     "peut désigner la maison d'un homme ; en allemand, *sein Haus*. L'allemand "
     "est plus précis sur le possesseur et plus rigoureux sur l'accord."),
    [
     {"faux": "Hery liebt sein Schwester.",
      "juste": "Hery liebt seine Schwester.",
      "pourquoi": "Schwester est féminin : la terminaison est -e, malgré un possesseur masculin."},
     {"faux": "Sie liebt sein Mann.",
      "juste": "Sie liebt ihren Mann.",
      "pourquoi": ("Le possesseur est « elle » : radical ihr. Et Mann est "
                   "masculin accusatif : ihren.")},
     {"faux": "Das ist mein Auto — correct, mais attention au datif : mit mein Auto.",
      "juste": "mit meinem Auto",
      "pourquoi": "Au datif neutre, le possessif prend -em, comme ein → einem."},
     {"faux": "Euer Vater ist nett — au nominatif pluriel : eure Eltern.",
      "juste": "eure Eltern",
      "pourquoi": "Le radical euer perd le -e- devant une terminaison : eure, euren, eurem."},
    ],
    ["**euer** perd le -e- intérieur devant une terminaison : *eure*, *euren*, "
     "*eurem*, mais *euer* seul au nominatif masculin/neutre.",
     "**unser** garde son -e- : *unsere*, *unserem*.",
     "Au génitif, le possessif prend la forme forte : *meines Vaters*.",
     "Le possessif ne s'emploie pas avec l'article : *das mein Auto* est faux."],
    [["mein", "", "mon, ma", "Das ist mein Bruder.", "C'est mon frère."],
     ["dein", "", "ton, ta", "Ist das dein Buch?", "C'est ton livre ?"],
     ["sein", "", "son, sa (à lui)", "Er liebt seine Frau.", "Il aime sa femme."],
     ["ihr", "", "son, sa (à elle) ; leur", "Sie liebt ihren Mann.", "Elle aime son mari."],
     ["unser", "", "notre", "Unser Haus ist alt.", "Notre maison est vieille."],
     ["euer", "", "votre", "Euer Garten ist schön.", "Votre jardin est beau."],
     ["Ihr", "", "votre (vouvoiement)", "Ist das Ihr Mantel?", "C'est votre manteau ?"],
     ["die Schwester", "-n", "la sœur", "Meine Schwester wohnt hier.", "Ma sœur habite ici."],
     ["der Bruder", "-ö+", "le frère", "Sein Bruder ist Lehrer.", "Son frère est professeur."],
     ["die Eltern", "", "les parents", "Ihre Eltern kommen morgen.", "Ses parents arrivent demain."],
     ["das Kind", "-er", "l'enfant", "Unser Kind ist krank.", "Notre enfant est malade."],
     ["der Nachbar", "-n", "le voisin", "Mein Nachbar hilft immer.", "Mon voisin aide toujours."],
     ["gehören", "", "appartenir", "Das Buch gehört mir.", "Le livre m'appartient."],
     ["die Wohnung", "-en", "l'appartement", "Unsere Wohnung ist klein.", "Notre appartement est petit."],
     ["der Mantel", "-ä", "le manteau", "Wo ist mein Mantel?", "Où est mon manteau ?"]],
    [{"titre": "mein — mon",
      "liste": [("mein", "mon"), ("meiner", "le mien"), ("meinetwegen", "à cause de moi"),
                ("mir", "à moi")]},
     {"titre": "gehören — appartenir",
      "liste": [("gehören", "appartenir"), ("der Besitzer", "le propriétaire"),
                ("besitzen", "posséder"), ("der Besitz", "la possession")]}],
    [("mein", "meinig-", "mon (forme pleine rare)"),
     ("gehören", "zugehören", "appartenir à"),
     ("das Eigentum", "der Besitz", "la propriété")],
    [("mein", "dein", "mon / ton"),
     ("unser", "euer", "notre / votre"),
     ("gehören", "borgen", "appartenir / prêter")],
    [["Das ist mein Bruder.", "C'est mon frère.", "Masculin nominatif, sans terminaison."],
     ["Das ist meine Schwester.", "C'est ma sœur.", "Féminin : -e."],
     ["Ich fahre mit meinem Auto.", "Je vais avec ma voiture.", "Datif neutre : -em."],
     ["Ist das deins?", "C'est le tien ?", "Possessif pronom, terminaison forte."],
     ["Das gehört mir.", "Cela m'appartient.", "Alternative avec gehören + datif."]],
    {"titre": "Der Familientag",
     "presentation": ("Une famille prépare une fête : chaque phrase contient un "
                      "possessif, et le nom possédé décide de l'accord."),
     "de": [
       "Hery: Wo ist mein Handy?",
       "Naina: Deins liegt auf dem Tisch. Und meine Tasche?",
       "Hery: Deine Tasche habe ich nicht gesehen. Frag deinen Bruder.",
       "Naina: Meinem Bruder gehört sie sowieso nicht.",
       "Hery: Seine Freundin hat sie vielleicht mitgenommen.",
       "Naina: Unsere Mutter kommt um sechs. Wir müssen fertig sein!",
       "Hery: Mit unserem Auto sind wir in zehn Minuten da.",
       "Naina: Gut. Und danach suchen wir deine Handy und meine Tasche.",
     ],
     "fr": [
       "Hery : Où est mon téléphone ?",
       "Naina : Le tien est sur la table. Et mon sac ?",
       "Hery : Je n'ai pas vu ton sac. Demande à ton frère.",
       "Naina : Il ne lui appartient de toute façon pas.",
       "Hery : Sa copine l'a peut-être emporté.",
       "Naina : Notre mère arrive à six heures. Il faut être prêts !",
       "Hery : Avec notre voiture, nous y sommes en dix minutes.",
       "Naina : Bien. Et ensuite nous cherchons ton téléphone et mon sac.",
     ]},
    ("Le possessif s'accorde avec le nom possédé, jamais avec le possesseur. "
     "Son radical dit qui possède (mein, dein, sein, ihr, unser, euer) ; sa "
     "terminaison suit ein/kein. Employé seul, il prend une terminaison forte : "
     "meins, deins."),
    ["mein / dein / sein / ihr / unser / euer / Ihr.",
     "L'accord se fait avec le nom possédé : seine Schwester, sein Bruder.",
     "Mêmes terminaisons que ein/kein.",
     "euer perd le -e- : eure, euren, eurem.",
     "Employé seul : meins, deins, unseres."],
    [
     {"de": "Hery liebt seine Schwester, und sie liebt ihren Bruder.",
      "mot_a_mot": "Hery aime sa sœur, et elle aime son frère",
      "fr": "Hery aime sa sœur, et elle aime son frère.",
      "cas": [["seine Schwester", "accusatif", "COD de lieben ; féminin : -e ; possesseur masculin"],
              ["ihren Bruder", "accusatif", "COD ; masculin : -en ; possesseur féminin"]],
      "note": "Même mot « son/sa » en français, deux radicaux en allemand : sein pour lui, ihr pour elle."},
     {"de": "Ich fahre mit meinem Auto, sie mit ihrem.",
      "mot_a_mot": "je vais avec ma voiture, elle avec la sienne",
      "fr": "J'y vais avec ma voiture, elle avec la sienne.",
      "cas": [["meinem Auto", "datif", "mit + datif ; neutre : -em"],
              ["ihrem", "datif", "possessif pronom, neutre datif : ihrem"]],
      "note": "Le possessif pronom garde la terminaison du cas : ihrem, pas ihr."},
     {"de": "Ist das euer Haus? — Nein, es gehört unseren Nachbarn.",
      "mot_a_mot": "est ce votre maison ? — non, elle appartient à nos voisins",
      "fr": "C'est votre maison ? — Non, elle appartient à nos voisins.",
      "cas": [["euer Haus", "nominatif", "neutre, euer sans terminaison"],
              ["unseren Nachbarn", "datif", "gehören + datif ; pluriel : -en"]],
      "note": "gehören + datif est une alternative élégante : elle évite d'employer deux possessifs."},
     {"de": "Die Kinder haben ihre Sachen in unseren Garten gelegt.",
      "mot_a_mot": "les enfants ont leurs affaires dans notre jardin posées",
      "fr": "Les enfants ont mis leurs affaires dans notre jardin.",
      "cas": [["ihre Sachen", "accusatif", "COD de legen ; pluriel : -e"],
              ["in unseren Garten", "accusatif", "mouvement vers → accusatif ; masculin : -en"]],
      "note": "ihre peut signifier « ses » (à elle) ou « leurs » : le contexte tranche."},
    ])


WASFUER = _base(
    "m02-l05", 5, 28,
    "Was für ein…? – nach der Art fragen",
    "Demander de quelle sorte : was für ein",
    ["Poser une question sur le type, la sorte d'un objet.",
     "Décliner was für ein comme ein.",
     "Distinguer was für ein de welcher.",
     "Répondre avec l'article indéfini."],
    ("*Was für ein* ne pose pas la question de l'identité, mais de la **sorte** : "
     "« quelle sorte de… ? ». *Welcher* demande à choisir dans un ensemble "
     "connu ; *was für ein* demande à décrire une catégorie. La nuance est "
     "précieuse en conversation et à l'oral de l'examen."),
    [
     {"titre": "1. La question : quelle sorte de",
      "texte": ("*Was für ein Auto fährst du?* « Quelle sorte de voiture "
                "conduis-tu ? » La réponse attend une **description** : une "
                "petite, une électrique, une vieille. *Welches Auto fährst du?* "
                "attend un **choix** parmi des voitures déjà évoquées.")},
     {"titre": "2. La déclinaison : ein porte la marque",
      "texte": ("Seul **ein** se décline dans le groupe *was für ein* : *Was für "
                "ein**en** Wein trinkst du?* (accusatif masculin) · *Was für "
                "ein**er** Wein ist das?* (nominatif masculin) · *Mit was für "
                "ein**em** Auto?* (datif neutre). Le groupe *was für* reste "
                "invariable.")},
     {"titre": "3. La réponse",
      "texte": ("On répond avec l'**article indéfini** ou sans article : *Was "
                "für ein Film ist das? — **Ein** romantischer Film.* · *Was für "
                "Brot möchten Sie? — **Schwarzbrot**.* La réponse reprend le "
                "genre du nom et l'adjectif se décline.")},
     {"titre": "4. was für ein au pluriel",
      "texte": ("Au pluriel, *ein* disparaît : *Was für **Bücher** liest du?* "
                "On peut aussi employer *was für welche* : *Was für welche "
                "meinst du?* — « lesquels, de quelle sorte ».")},
     {"titre": "5. L'exclamation",
      "texte": ("La même structure sert à s'exclamer : *Was für ein schönes "
                "Wetter!* « Quel beau temps ! » Ici, l'adjectif se décline "
                "normalement après ein : *ein schön**es** Wetter*.")},
    ],
    ("Le français distingue « quel » (choix) et « quelle sorte de » "
     "(catégorie) — mais emploie souvent « quel » pour les deux. L'allemand "
     "sépare nettement : *welcher* pour choisir, *was für ein* pour décrire. "
     "Poser *welches* quand l'ensemble n'est pas connu produit un étonnement."),
    [
     {"faux": "Was für Wein trinkst du? (accusatif masculin)",
      "juste": "Was für einen Wein trinkst du?",
      "pourquoi": "ein se décline : accusatif masculin → einen."},
     {"faux": "Was für einer Film ist das?",
      "juste": "Was für ein Film ist das?",
      "pourquoi": "Au nominatif masculin, ein ne prend pas de terminaison."},
     {"faux": "Welches Auto ist das für ein?",
      "juste": "Was für ein Auto ist das?",
      "pourquoi": "L'ordre des mots est fixe : was für ein + nom."},
     {"faux": "Was für ein Wetter! (sans adjectif, pour s'exclamer d'un beau temps)",
      "juste": "Was für ein schönes Wetter!",
      "pourquoi": "L'exclamation porte sur l'adjectif, qui se décline après ein."},
    ],
    ["Au pluriel, *ein* ne s'emploie pas : *Was für Filme?*",
     "*So ein* est un équivalent familier : *So ein Pech!* « Quelle malchance ! »",
     "*Was für* peut se séparer : *Was ist das für ein Gerät?* — les deux "
     "ordres sont corrects, le second plus fréquent à l'oral.",
     "Ne pas confondre avec *wofür* (« pour quoi ») : *Wofür ist das?*"],
    [["Was für ein…", "", "quelle sorte de", "Was für ein Auto ist das?", "Quelle sorte de voiture est-ce ?"],
     ["welcher", "", "quel (choix)", "Welches Auto nimmst du?", "Quelle voiture prends-tu ?"],
     ["die Sorte", "-n", "la sorte", "Diese Sorte mag ich.", "J'aime cette sorte."],
     ["die Art", "-en", "le genre, la manière", "Eine besondere Art.", "Un genre particulier."],
     ["das Gerät", "-e", "l'appareil", "Was für ein Gerät ist das?", "Quel appareil est-ce ?"],
     ["der Geschmack", "-ä+e", "le goût", "Was für einen Geschmack hat es?", "Quel goût a-t-il ?"],
     ["die Marke", "-n", "la marque", "Welche Marke kaufen Sie?", "Quelle marque achetez-vous ?"],
     ["die Größe", "-n", "la taille", "Was für eine Größe brauchen Sie?", "Quelle taille vous faut-il ?"],
     ["die Farbe", "-n", "la couleur", "Was für eine Farbe magst du?", "Quelle couleur aimes-tu ?"],
     ["das Material", "-ien", "le matériau", "Was für ein Material ist das?", "Quel matériau est-ce ?"],
     ["empfehlen", "empfahl, hat empfohlen", "recommander", "Was empfehlen Sie mir?", "Que me recommandez-vous ?"],
     ["ausprobieren", "", "essayer", "Probieren Sie diese Sorte.", "Essayez cette sorte."],
     ["die Qualität", "-en", "la qualité", "Die Qualität ist gut.", "La qualité est bonne."],
     ["der Unterschied", "-e", "la différence", "Was ist der Unterschied?", "Quelle est la différence ?"],
     ["unbekannt", "", "inconnu", "Eine unbekannte Marke.", "Une marque inconnue."]],
    [{"titre": "die Art — la sorte",
      "liste": [("die Art", "la sorte"), ("artenreich", "varié"),
                ("die Art und Weise", "la manière"), ("die Tierart", "l'espèce animale")]},
     {"titre": "fragen — demander",
      "liste": [("fragen", "demander"), ("die Frage", "la question"),
                ("nachfragen", "demander une précision"), ("die Nachfrage", "la demande")]}],
    [("was für ein", "so ein", "quelle sorte de / une telle"),
     ("welcher", "was für ein", "quel (choix) / quelle sorte"),
     ("die Sorte", "die Art", "la sorte / le genre")],
    [("was für ein", "kein", "quelle sorte / aucun"),
     ("bekannt", "unbekannt", "connu / inconnu"),
     ("gleich", "unterschiedlich", "identique / différent")],
    [["Was für ein Auto fährst du?", "Quelle sorte de voiture conduis-tu ?", "Question sur le type."],
     ["Was für einen Wein möchtest du?", "Quelle sorte de vin veux-tu ?", "Accusatif masculin : einen."],
     ["So ein Pech!", "Quelle malchance !", "Équivalent familier."],
     ["Was ist das für ein Gerät?", "Quel appareil est-ce ?", "Ordre séparé, fréquent à l'oral."],
     ["Welche Größe brauchen Sie?", "Quelle taille vous faut-il ?", "welcher quand il faut choisir."]],
    {"titre": "Im Geschäft",
     "presentation": ("Un client cherche un cadeau sans savoir ce qu'il veut : "
                      "le vendeur l'aide à préciser la sorte."),
     "de": [
       "Verkäuferin: Was kann ich für Sie tun?",
       "Kunde: Ich suche ein Geschenk, aber ich weiß nicht, was für eines.",
       "Verkäuferin: Was für eine Person ist es denn?",
       "Kunde: Eine Kollegin, sie mag Natur und Tiere.",
       "Verkäuferin: Was für ein Buch wäre das? Ein Sachbuch?",
       "Kunde: Vielleicht. Welches würden Sie empfehlen?",
       "Verkäuferin: Dieses hier. Was für ein schönes Buch — und es kostet nur zwölf Euro.",
       "Kunde: Perfekt. So ein Geschenk suchte ich.",
     ],
     "fr": [
       "Vendeuse : Que puis-je faire pour vous ?",
       "Client : Je cherche un cadeau, mais je ne sais pas quelle sorte.",
       "Vendeuse : Quelle sorte de personne est-ce ?",
       "Client : Une collègue, elle aime la nature et les animaux.",
       "Vendeuse : Quelle sorte de livre conviendrait ? Un documentaire ?",
       "Client : Peut-être. Lequel recommanderiez-vous ?",
       "Vendeuse : Celui-ci. Quel beau livre — et il ne coûte que douze euros.",
       "Client : Parfait. C'est une telle sorte de cadeau que je cherchais.",
     ]},
    ("was für ein demande la **sorte**, welcher demande le **choix**. Seul ein "
     "se décline dans le groupe. Au pluriel, ein disparaît. La structure sert "
     "aussi à s'exclamer : Was für ein schönes Wetter!"),
    ["was für ein + nom = quelle sorte de.",
     "Seul ein se décline : was für einen Wein, mit was für einem Auto.",
     "welcher = lequel, quand il faut choisir dans un ensemble connu.",
     "Pluriel : was für Bücher, sans ein.",
     "Exclamation : Was für ein schönes Wetter!"],
    [
     {"de": "Was für einen Wein möchten Sie?",
      "mot_a_mot": "quelle sorte de vin voudriez vous",
      "fr": "Quelle sorte de vin voudriez-vous ?",
      "cas": [["einen Wein", "accusatif", "COD de möchten ; masculin : einen (seul ein se décline)"]],
      "note": "was für reste invariable : seule la terminaison de ein porte le cas."},
     {"de": "Was für ein Gerät ist das? — Ein kleines Radio.",
      "mot_a_mot": "quelle sorte d'appareil est cela ? — un petit radio",
      "fr": "Quel appareil est-ce ? — Une petite radio.",
      "cas": [["ein Gerät", "nominatif", "attribut ; neutre : ein sans terminaison"],
              ["Ein kleines Radio", "nominatif", "réponse avec l'indéfini ; l'adjectif prend -es"]],
      "note": "La réponse reprend l'indéfini et décline l'adjectif : c'est là que se voit la maîtrise."},
     {"de": "So ein Glück! Was für ein schöner Tag!",
      "mot_a_mot": "une telle chance ! quelle sorte de beau jour !",
      "fr": "Quelle chance ! Quelle belle journée !",
      "cas": [["ein schöner Tag", "nominatif", "exclamation ; masculin : -er"]],
      "note": "L'exclamation suit la même grammaire que la question : seul ein se décline."},
     {"de": "Was für Bücher liest du? — Ich lese Krimis und Romane.",
      "mot_a_mot": "quelles sortes de livres lis tu ? — je lis polars et romans",
      "fr": "Quelle sorte de livres lis-tu ? — Je lis des polars et des romans.",
      "cas": [["Bücher", "accusatif", "COD pluriel, sans ein"]],
      "note": "Au pluriel, ein n'existe pas : le groupe se réduit à was für + nom."},
    ])


GENITIF_NOMS = _base(
    "m02-l06", 6, 26,
    "Der Genitiv von Namen: Julias Schwester",
    "Le génitif des noms propres : le -s du possesseur",
    ["Former le génitif d'un nom propre avec -s.",
     "Savoir quand employer l'apostrophe.",
     "Distinguer « von + datif » du génitif en -s.",
     "Éviter le calque de l'anglais."],
    ("Le français dit « la sœur de Julia ». L'allemand dispose de deux "
     "solutions : *die Schwester **von** Julia* (avec von + datif) ou *Julias "
     "Schwester* (génitif en **-s**). La seconde est plus courte, plus "
     "élégante, et obligatoire à l'écrit soigné."),
    [
     {"titre": "1. La règle : -s sans apostrophe",
      "texte": ("Un nom propre prend **-s** au génitif, sans apostrophe : "
                "*Julias Schwester*, *Peters Auto*, *Berlins Geschichte*. "
                "L'apostrophe que le français ou l'anglais emploient n'existe "
                "pas en allemand.")},
     {"titre": "2. La seule apostrophe : les noms en -s, -ß, -x, -z",
      "texte": ("Quand le nom se termine déjà par un son sifflant, on ajoute "
                "une **apostrophe seule** : *Frau Weiß' Kollegin*, *Max' "
                "Bruder*, *Liz' Freund*. Sans elle, on ne saurait plus où finit "
                "le nom.")},
     {"titre": "3. von + datif : l'alternative",
      "texte": ("Avec un nom commun ou un nom propre long, on préfère souvent "
                "*von* : *die Freundin **von** Jonas*, *das Ende **von** dem "
                "Film*. À l'oral, c'est la solution la plus fréquente — et "
                "toujours correcte, même si le génitif en -s est plus soutenu.")},
     {"titre": "4. L'ordre : le possesseur d'abord",
      "texte": ("*Julias Schwester* = la sœur de Julia. Le possesseur est "
                "**devant**, sans article. C'est l'inverse du français « la sœur "
                "de Julia » : plus besoin de préposition, le -s suffit.")},
     {"titre": "5. Quand employer quoi",
      "texte": ("**Génitif en -s** : noms propres courts, titres, écrit soigné. "
                "**von + datif** : noms communs, noms propres longs, langue "
                "orale. Les deux sont justes ; le premier est plus élégant, le "
                "second plus courant.")},
    ],
    ("Le français n'a pas de génitif : il emploie « de ». L'allemand ajoute "
     "une marque sur le nom lui-même, comme l'anglais, mais **sans "
     "apostrophe** — sauf après un son sifflant. Attention au faux ami : "
     "l'apostrophe anglaise (*Julia's*) est une faute en allemand."),
    [
     {"faux": "Julia's Schwester ist nett.",
      "juste": "Julias Schwester ist nett.",
      "pourquoi": "Pas d'apostrophe en allemand, sauf après -s, -ß, -x, -z."},
     {"faux": "Die Schwester von Julias ist nett.",
      "juste": "Die Schwester von Julia ist nett. — ou : Julias Schwester ist nett.",
      "pourquoi": "Après von, le nom reste au datif sans -s : von Julia."},
     {"faux": "Die Schwester Julias ist nett. (correct mais rare à l'oral)",
      "juste": "Julias Schwester ist nett.",
      "pourquoi": "En allemand, le possesseur se place devant : l'ordre français ne se transpose pas."},
     {"faux": "Max's Bruder kommt.",
      "juste": "Max' Bruder kommt.",
      "pourquoi": "Max finit par un son sifflant : apostrophe seule, sans -s."},
    ],
    ["Les noms de villes prennent aussi le -s : *Münchens Straßen*, *Wiens "
     "Kaffeehäuser*.",
     "Les noms propres en -e peuvent prendre -ns au lieu de -s à l'écrit "
     "soutenu : *Goethens Werke* — rare aujourd'hui.",
     "On ne met jamais l'article devant le nom propre au génitif : *des Julias* "
     "est faux."],
    [["der Genitiv", "", "le génitif", "Der Genitiv von Namen.", "Le génitif des noms."],
     ["der Name", "-n", "le nom", "Ein langer Name.", "Un nom long."],
     ["die Schwester", "-n", "la sœur", "Julias Schwester.", "La sœur de Julia."],
     ["das Auto", "-s", "la voiture", "Peters Auto ist neu.", "La voiture de Peter est neuve."],
     ["die Stadt", "-ä+e", "la ville", "Berlins Straßen sind breit.", "Les rues de Berlin sont larges."],
     ["das Ende", "-n", "la fin", "Das Ende des Films.", "La fin du film."],
     ["die Freundin", "-nen", "l'amie", "Die Freundin von Jonas.", "L'amie de Jonas."],
     ["gehören", "", "appartenir", "Das Auto gehört Peter.", "La voiture appartient à Peter."],
     ["der Besitzer", "-", "le propriétaire", "Der Besitzer des Hauses.", "Le propriétaire de la maison."],
     ["die Geschichte", "-n", "l'histoire", "Berlins Geschichte ist lang.", "L'histoire de Berlin est longue."],
     ["die Straße", "-n", "la rue", "Wiens Straßen.", "Les rues de Vienne."],
     ["der Kollege", "-n", "le collègue", "Frau Weiß' Kollege.", "Le collègue de Mme Weiss."],
     ["das Werke", "-e", "l'œuvre", "Goethes Werke.", "Les œuvres de Goethe."],
     ["kurz", "", "court", "Ein kurzer Name.", "Un nom court."],
     ["elegant", "", "élégant", "Eine elegante Lösung.", "Une solution élégante."]],
    [{"titre": "der Name — le nom",
      "liste": [("der Name", "le nom"), ("namens", "du nom de"),
                ("der Vorname", "le prénom"), ("der Nachname", "le nom de famille")]},
     {"titre": "gehören — appartenir",
      "liste": [("gehören", "appartenir"), ("der Besitz", "la possession"),
                ("besitzen", "posséder"), ("eigen", "propre (à soi)")]}],
    [("Julias Schwester", "die Schwester von Julia", "génitif en -s / von + datif"),
     ("Peters Auto", "das Auto von Peter", "deux constructions correctes"),
     ("gehören", "besitzen", "appartenir / posséder")],
    [("der Genitiv", "der Nominativ", "le génitif / le nominatif"),
     ("kurz", "lang", "court / long"),
     ("elegant", "umständlich", "élégant / alambiqué")],
    [["Julias Schwester wohnt in Berlin.", "La sœur de Julia habite à Berlin.", "-s sans apostrophe."],
     ["Max' Bruder kommt später.", "Le frère de Max arrive plus tard.", "Apostrophe après sifflante."],
     ["Die Freundin von Jonas ist Ärztin.", "L'amie de Jonas est médecin.", "von + datif."],
     ["Berlins Straßen sind breit.", "Les rues de Berlin sont larges.", "Nom de ville au génitif."],
     ["Das ist Peters Auto.", "C'est la voiture de Peter.", "Possesseur devant, sans article."]],
    {"titre": "Wem gehört das?",
     "presentation": ("Dans un vestiaire, on cherche à qui appartient quoi. "
                      "Deux constructions alternent : -s et von."),
     "de": [
       "Vola: Ist das Julias Tasche?",
       "Hery: Nein, Julias Tasche ist rot. Diese hier ist schwarz.",
       "Vola: Vielleicht ist es die Tasche von Max?",
       "Hery: Max' Tasche hat einen Aufnäher. Diese hat keinen.",
       "Vola: Und der Schirm?",
       "Hery: Der Schirm gehört Frau Weiß' Tochter.",
       "Vola: Ich frage sie. Übrigens, ist das Peters Jacke?",
       "Hery: Ja, Peters Jacke hängt immer hier.",
     ],
     "fr": [
       "Vola : C'est le sac de Julia ?",
       "Hery : Non, le sac de Julia est rouge. Celui-ci est noir.",
       "Vola : C'est peut-être le sac de Max ?",
       "Hery : Le sac de Max a un écusson. Celui-ci n'en a pas.",
       "Vola : Et le parapluie ?",
       "Hery : Le parapluie appartient à la fille de Mme Weiss.",
       "Vola : Je vais lui demander. Au fait, c'est la veste de Peter ?",
       "Hery : Oui, la veste de Peter est toujours ici.",
     ]},
    ("Le génitif d'un nom propre se forme avec -s, sans apostrophe : Julias "
     "Schwester. L'apostrophe seule apparaît après -s, -ß, -x, -z : Max' "
     "Bruder. L'alternative von + datif est toujours correcte et plus "
     "fréquente à l'oral."),
    ["Julias Schwester, Peters Auto : -s sans apostrophe.",
     "Max', Liz', Frau Weiß' : apostrophe seule après un son sifflant.",
     "von + datif : alternative toujours correcte.",
     "Le possesseur se place devant, sans article.",
     "Noms de villes : Berlins Straßen."],
    [
     {"de": "Julias Schwester arbeitet in einem Krankenhaus.",
      "mot_a_mot": "de Julia sœur travaille dans un hôpital",
      "fr": "La sœur de Julia travaille dans un hôpital.",
      "cas": [["Julias", "génitif", "nom propre féminin + -s, marque de possession"],
              ["in einem Krankenhaus", "datif", "in + datif, position"]],
      "note": "Le -s remplace la préposition française « de » : pas d'apostrophe, pas d'article."},
     {"de": "Max' Bruder ist mit Peters Auto gekommen.",
      "mot_a_mot": "de Max frère est avec de Peter voiture venu",
      "fr": "Le frère de Max est venu avec la voiture de Peter.",
      "cas": [["Max'", "génitif", "nom en -x : apostrophe seule"],
              ["mit Peters Auto", "datif", "mit + datif ; le génitif Peters reste invariable"]],
      "note": "Peters est déjà au génitif : il ne change pas quand le groupe passe au datif."},
     {"de": "Die Freundin von Jonas wohnt in Berlins Zentrum.",
      "mot_a_mot": "l'amie de Jonas habite dans de Berlin centre",
      "fr": "L'amie de Jonas habite dans le centre de Berlin.",
      "cas": [["von Jonas", "datif", "von + datif, alternative au génitif"],
              ["Berlins Zentrum", "génitif", "nom de ville + -s"]],
      "note": "Les deux constructions coexistent dans la même phrase : von pour la personne, -s pour la ville."},
     {"de": "Das ist nicht mein Buch, sondern Julias.",
      "mot_a_mot": "ce n'est pas mon livre, mais de Julia",
      "fr": "Ce n'est pas mon livre, mais celui de Julia.",
      "cas": [["Julias", "génitif", "le nom seul suffit, sans répéter Buch"]],
      "note": "Le génitif en -s peut être employé seul : il remplace le nom déjà cité."},
    ])

LECONS_GRAMMAIRE_2 = [POSSESSIV, WASFUER, GENITIF_NOMS]
