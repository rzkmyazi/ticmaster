# -*- coding: utf-8 -*-
"""V2.5 — Programme des matières non-TIC : Histoire-Géographie, EPS, Anglais, Philosophie.

Objectif : que les **exercices**, les **examens trimestriels** et les **battles**
existent réellement dans chaque matière (sans quoi les onglets seraient vides).

Contenu créé une seule fois, pour chaque matière :

* 1 cours (module) avec 2 leçons ;
* 1 exercice corrigé (6 questions) ;
* 1 examen trimestriel (6 questions).

Règles :

* **idempotent** : on ne crée le contenu que si la matière ne contient aucun module ;
* **aucune suppression** : si le fondateur a déjà ajouté ses propres cours dans une
  matière, le programme automatique ne s'y ajoute pas ;
* les questions sont vérifiables (faits stables) et expliquées une par une.
"""
from __future__ import annotations

from .extensions import db


def _q(question, options, correct, explication):
    return (question, options, correct, explication)


# --------------------------------------------------------------------------- #
# Contenu par matière
# --------------------------------------------------------------------------- #
PROGRAMME: dict[str, dict] = {
    "histoire-geographie": {
        "module": {
            "title": "Repères d'histoire et de géographie",
            "summary": "Se repérer dans le temps et dans l'espace : dates clés, continents, océans.",
            "level": "",
            "lessons": [
                ("Se repérer dans le temps",
                 """## Pourquoi des repères ?

L'histoire ne se retient pas comme une liste de dates : elle se comprend par **causes,
événements, conséquences**. Quelques repères structurent le programme scolaire.

## Dates à connaître

- **1789** — Révolution française, Déclaration des droits de l'homme.
- **1914-1918** — Première Guerre mondiale.
- **1939-1945** — Seconde Guerre mondiale ; création de l'**ONU** en 1945.
- **26 juin 1960** — indépendance de **Madagascar**.

## Les grandes périodes

Préhistoire, Antiquité, Moyen Âge, époque moderne, époque contemporaine.
Chaque période se définit par des ruptures : invention de l'écriture, chute de l'Empire romain,
imprimerie, révolutions industrielles, numérique.
"""),
                ("Se repérer dans l'espace",
                 """## Le globe

La Terre est découpée par des lignes imaginaires :

- l'**équateur** sépare l'hémisphère Nord et l'hémisphère Sud ;
- les **méridiens** (dont le méridien de Greenwich) mesurent la longitude ;
- les **parallèles** mesurent la latitude.

## Continents et océans

Six continents : Afrique, Amérique du Nord, Amérique du Sud, Asie, Europe, Océanie
(l'Antarctique est traité à part).

Cinq océans : Pacifique, Atlantique, Indien, Arctique, Austral.

## Madagascar

Madagascar est une **île de l'océan Indien**, au sud-est de l'Afrique, séparée du continent par
le canal du Mozambique. Sa capitale est **Antananarivo** et sa langue officielle, avec le
français, est le **malgache**.
"""),
            ],
            "exercise": {
                "title": "Quiz — Repères d'histoire et de géographie",
                "description": "Dates, continents, océans et repères de Madagascar.",
                "questions": [
                    _q("En quelle année Madagascar a-t-elle accédé à l'indépendance ?",
                       ["1958", "1960", "1972", "1975"], 2,
                       "L'indépendance est proclamée le 26 juin 1960."),
                    _q("Quelle est la capitale de Madagascar ?",
                       ["Toamasina", "Antsirabe", "Antananarivo", "Mahajanga"], 3,
                       "Antananarivo est la capitale politique et administrative."),
                    _q("La Première Guerre mondiale s'est déroulée de :",
                       ["1914 à 1918", "1939 à 1945", "1905 à 1910", "1920 à 1925"], 1,
                       "1914-1918, quatre années de guerre."),
                    _q("Quelle ligne imaginaire sépare l'hémisphère Nord de l'hémisphère Sud ?",
                       ["Le méridien de Greenwich", "L'équateur", "Le tropique du Capricorne",
                        "La ligne de changement de date"], 2,
                       "L'équateur est le parallèle de latitude 0°."),
                    _q("Madagascar se situe dans :",
                       ["L'océan Atlantique", "L'océan Pacifique", "L'océan Indien", "La mer Méditerranée"], 3,
                       "Madagascar est une île de l'océan Indien."),
                    _q("L'ONU a été créée en :",
                       ["1919", "1939", "1945", "1960"], 3,
                       "L'Organisation des Nations unies naît en 1945, après la Seconde Guerre mondiale."),
                ],
            },
            "exam": {
                "title": "Examen trimestriel — Histoire-Géographie",
                "term": "T1",
                "questions": [
                    _q("La prise de la Bastille a lieu en :",
                       ["1789", "1815", "1848", "1870"], 1,
                       "Le 14 juillet 1789 marque le début de la Révolution française."),
                    _q("Quel océan borde l'ouest de l'Afrique ?",
                       ["L'océan Indien", "L'océan Atlantique", "L'océan Pacifique", "L'océan Arctique"], 2,
                       "L'Atlantique borde la côte ouest du continent africain."),
                    _q("La Seconde Guerre mondiale a pris fin en :",
                       ["1943", "1944", "1945", "1946"], 3,
                       "Armistice de 1945 ; la capitulation japonaise a lieu en septembre 1945."),
                    _q("Le canal qui sépare Madagascar de l'Afrique s'appelle :",
                       ["Le canal de Suez", "Le canal du Mozambique", "Le canal de Panama",
                        "Le détroit de Malacca"], 2,
                       "Le canal du Mozambique, large d'environ 400 km."),
                    _q("Un méridien mesure :",
                       ["La latitude", "La longitude", "L'altitude", "La profondeur"], 2,
                       "Les méridiens donnent la longitude, les parallèles la latitude."),
                    _q("Les langues officielles de Madagascar sont :",
                       ["Le malgache et l'anglais", "Le malgache et le français",
                        "Le français seulement", "Le malgache seulement"], 2,
                       "La Constitution reconnaît le malgache et le français."),
                ],
            },
        }
    },
    "eps": {
        "module": {
            "title": "Santé, endurance et esprit d'équipe",
            "summary": "Bien s'échauffer, s'hydrater, comprendre les règles des sports collectifs.",
            "level": "",
            "lessons": [
                ("Préparer son corps : échauffement et récupération",
                 """## L'échauffement

Avant tout effort, l'échauffement **prépare les muscles et le cœur** et réduit le risque de
blessure. Il dure de 10 à 15 minutes :

1. une phase d'activation (petite course, 3 à 5 minutes) ;
2. des mobilisations articulaires (chevilles, genoux, hanches, épaules) ;
3. des étirements dynamiques ;
4. quelques accélérations progressives.

## Pendant l'effort

- **s'hydrater régulièrement**, avant d'avoir soif ;
- respecter une intensité adaptée à son niveau ;
- s'arrêter en cas de douleur vive, de vertige ou d'essoufflement anormal.

## Après l'effort

La récupération comprend un retour au calme, des étirements lents et du repos.
Le sommeil et une alimentation équilibrée font partie de l'entraînement.
"""),
                ("Les sports collectifs et leurs règles de base",
                 """## Football

Deux équipes de **11 joueurs** (dont un gardien), deux mi-temps de **45 minutes**, un ballon,
deux buts. Le hors-jeu limite l'attente du ballon devant le but adverse.

## Basketball

Deux équipes de **5 joueurs**. Selon les règles internationales (FIBA), la rencontre se joue en
**4 quart-temps de 10 minutes**. Le panier à 3 points dépend de la distance au cercle.

## Volleyball

Deux équipes de **6 joueurs**, trois touches de balle maximum par camp, point marqué quand le
ballon touche le sol adverse.

## Handball

Deux équipes de **7 joueurs** (dont le gardien), deux mi-temps de 30 minutes.

## L'esprit d'équipe

Respecter l'adversaire, l'arbitre et ses partenaires est aussi important que la victoire :
c'est la **sportivité**.
"""),
            ],
            "exercise": {
                "title": "Quiz — EPS : règles et santé",
                "description": "Règles des sports collectifs, échauffement et hydratation.",
                "questions": [
                    _q("Combien de joueurs compte une équipe de football sur le terrain ?",
                       ["9", "10", "11", "12"], 3, "Onze joueurs, gardien compris."),
                    _q("Une mi-temps de football réglementaire dure :",
                       ["30 minutes", "40 minutes", "45 minutes", "60 minutes"], 3,
                       "Deux mi-temps de 45 minutes."),
                    _q("L'échauffement sert principalement à :",
                       ["Augmenter le poids", "Préparer les muscles et réduire les blessures",
                        "Remplacer l'entraînement", "Fatiguer l'adversaire"], 2,
                       "Il prépare le corps à l'effort."),
                    _q("Quel sport se joue avec un volant ?",
                       ["Le handball", "Le badminton", "Le basketball", "Le rugby"], 2,
                       "Le volant est l'engin du badminton."),
                    _q("En volleyball, une équipe aligne :",
                       ["5 joueurs", "6 joueurs", "7 joueurs", "11 joueurs"], 2,
                       "Six joueurs par équipe sur le terrain."),
                    _q("Pendant un effort, il faut boire :",
                       ["Seulement à la fin", "Régulièrement, avant d'avoir soif",
                        "Jamais pendant l'effort", "Uniquement des sodas"], 2,
                       "L'hydratation régulière évite la déshydratation."),
                ],
            },
            "exam": {
                "title": "Examen trimestriel — EPS",
                "term": "T1",
                "questions": [
                    _q("Un match de basketball (règles FIBA) se joue en :",
                       ["2 mi-temps de 20 minutes", "4 quart-temps de 10 minutes",
                        "3 périodes de 15 minutes", "1 période de 40 minutes"], 2,
                       "Quatre quart-temps de dix minutes."),
                    _q("Combien de joueurs par équipe au handball sur le terrain ?",
                       ["5", "6", "7", "11"], 3, "Sept joueurs, gardien compris."),
                    _q("Quelle filière d'effort caractérise la course de fond ?",
                       ["L'explosivité", "L'endurance", "La force maximale", "La souplesse"], 2,
                       "La course de fond développe l'endurance."),
                    _q("Quel nutriment participe le plus à la construction des muscles ?",
                       ["Les lipides", "Les protéines", "Les sucres rapides", "L'eau gazeuse"], 2,
                       "Les protéines sont les briques des muscles."),
                    _q("Le fair-play consiste à :",
                       ["Gagner à tout prix", "Respecter adversaires, arbitre et partenaires",
                        "Contester les décisions", "Éviter l'échauffement"], 2,
                       "La sportivité fait partie de l'apprentissage."),
                    _q("Après un effort intense, la récupération comprend :",
                       ["Un repas très gras", "Un retour au calme et des étirements",
                        "Une séance de sprint immédiate", "Aucune précaution"], 2,
                       "Le retour au calme limite les courbatures et protège le cœur."),
                ],
            },
        }
    },
    "anglais": {
        "module": {
            "title": "English basics — se présenter et communiquer",
            "summary": "Vocabulaire de base, présent simple, verbes irréguliers et formules de politesse.",
            "level": "",
            "lessons": [
                ("Greetings and introductions",
                 """## Saluer selon le moment

| Moment | Formule | Sens |
|---|---|---|
| Le matin | **Good morning** | Bonjour (matin) |
| L'après-midi | **Good afternoon** | Bonjour (après-midi) |
| Le soir | **Good evening** | Bonsoir |
| Pour partir | **Goodbye / See you** | Au revoir |

## Se présenter

- *My name is …* → Je m'appelle …
- *I am a student.* → Je suis élève.
- *I am from Madagascar.* → Je viens de Madagascar.
- *Nice to meet you.* → Enchanté(e).

## Remercier et s'excuser

*Thank you* (merci) → *You're welcome* (de rien).
*Sorry* (désolé) → *That's all right* (ce n'est rien).
"""),
                ("Grammar essentials",
                 """## Le présent simple

On l'emploie pour les habitudes et les vérités générales.

- *I **go** to school every day.*
- *She **goes** to school every day.* → **-s** à la 3ᵉ personne du singulier.

## Le verbe *to be*

| Personne | Forme |
|---|---|
| I | am |
| You / We / They | are |
| He / She / It | is |

## Les verbes irréguliers utiles

| Infinitif | Prétérit | Participe passé |
|---|---|---|
| go | went | gone |
| see | saw | seen |
| have | had | had |
| write | wrote | written |

## Le pluriel

*child → children*, *man → men*, *woman → women*, *person → people*.
Les comparatifs : *good → better → the best*.
"""),
            ],
            "exercise": {
                "title": "Quiz — English basics",
                "description": "Salutations, présent simple, pluriels et verbes irréguliers.",
                "questions": [
                    _q("Comment dit-on « bonjour » le matin en anglais ?",
                       ["Good night", "Good morning", "Good evening", "Goodbye"], 2,
                       "Good morning s'emploie le matin."),
                    _q("Que signifie « Thank you » ?",
                       ["S'il vous plaît", "Merci", "Pardon", "Bonsoir"], 2,
                       "Thank you = merci."),
                    _q("Le pluriel de « child » est :",
                       ["childs", "childes", "children", "childrens"], 3,
                       "Pluriel irrégulier : children."),
                    _q("Complétez : « She ___ to school every day. »",
                       ["go", "goes", "going", "gone"], 2,
                       "Présent simple, 3ᵉ personne : goes."),
                    _q("Le prétérit de « go » est :",
                       ["goed", "gone", "went", "going"], 3,
                       "go → went → gone."),
                    _q("Comment dit-on « ordinateur » en anglais ?",
                       ["Calculator", "Computer", "Screen", "Keyboard"], 2,
                       "Computer = ordinateur."),
                ],
            },
            "exam": {
                "title": "Examen trimestriel — Anglais",
                "term": "T1",
                "questions": [
                    _q("Complétez : « I ___ a student. »",
                       ["is", "are", "am", "be"], 3, "I am = je suis."),
                    _q("Le comparatif de « good » est :",
                       ["gooder", "better", "best", "more good"], 2,
                       "good → better → the best."),
                    _q("Que signifie « Nice to meet you » ?",
                       ["À bientôt", "Enchanté de vous rencontrer", "Comment allez-vous ?",
                        "Excusez-moi"], 2,
                       "Formule utilisée lors d'une première rencontre."),
                    _q("Le pluriel de « person » est :",
                       ["persons", "people", "peoples", "personnes"], 2,
                       "Person → people (pluriel irrégulier)."),
                    _q("Choisissez la phrase correcte au présent simple :",
                       ["He go to school.", "He goes to school.", "He going to school.",
                        "He gone to school."], 2,
                       "À la 3ᵉ personne du singulier, le verbe prend un -s."),
                    _q("« Goodbye » signifie :",
   ["Bonjour", "Bonsoir", "Au revoir", "Bonne nuit"], 3,
                       "Goodbye = au revoir."),
                ],
            },
        }
    },
    "philosophie": {
        "module": {
            "title": "Penser par soi-même : notions et méthodes",
            "summary": "Qu'est-ce que philosopher ? Notions, auteurs et structure de la dissertation.",
            "level": "",
            "lessons": [
                ("Qu'est-ce que philosopher ?",
                 """## Étymologie

**Philosophie** vient du grec *philia* (amour) et *sophia* (sagesse) : littéralement
« amour de la sagesse ». Philosopher, c'est chercher à **comprendre** plutôt qu'à accumuler
des opinions.

## Les grandes questions

- Que puis-je connaître ? (théorie de la connaissance)
- Que dois-je faire ? (morale et éthique)
- Que m'est-il permis d'espérer ?
- Qu'est-ce que l'homme ?

## Des auteurs à connaître

- **Socrate** (Ve siècle av. J.-C.) : la **maïeutique**, l'art d'accoucher les esprits par le
  questionnement. « Connais-toi toi-même. »
- **Platon**, son élève : la théorie des Idées, *La République*.
- **Descartes** (XVIIᵉ siècle) : « **Je pense, donc je suis** » — le doute méthodique.
- **Kant** (XVIIIᵉ siècle) : les Lumières, *Sapere aude* — « ose penser par toi-même ».
- **Rousseau** et **Voltaire** : philosophes des Lumières.
"""),
                ("Raisonner : le syllogisme et la dissertation",
                 """## Le syllogisme

Raisonnement déductif en trois propositions :

1. **Majeure** : Tous les hommes sont mortels.
2. **Mineure** : Socrate est un homme.
3. **Conclusion** : Donc Socrate est mortel.

La validité du raisonnement ne garantit pas la vérité des prémisses : d'où l'importance de les
vérifier.

## Les sophismes courants

- **Ad hominem** : attaquer la personne au lieu de l'argument.
- **Pétition de principe** : supposer ce qu'on veut démontrer.
- **Faux dilemme** : ne présenter que deux options alors qu'il en existe d'autres.

## Structure d'une dissertation

1. **Introduction** : accroche, définition des termes, problématique, annonce du plan.
2. **Développement** : deux ou trois parties, chacune avec argument + exemple + référence.
3. **Conclusion** : réponse à la problématique, ouverture.
"""),
            ],
            "exercise": {
                "title": "Quiz — Philosophie : notions et auteurs",
                "description": "Étymologie, auteurs majeurs, syllogisme et sophismes.",
                "questions": [
                    _q("Que signifie étymologiquement « philosophie » ?",
                       ["Amour de la sagesse", "Science des nombres", "Art de discuter",
                        "Étude des astres"], 1,
                       "Du grec philia (amour) et sophia (sagesse)."),
                    _q("« Je pense, donc je suis » est une formule de :",
                       ["Platon", "Descartes", "Kant", "Aristote"], 2,
                       "Descartes, Discours de la méthode (1637)."),
                    _q("La maïeutique est associée à :",
                       ["Socrate", "Rousseau", "Voltaire", "Kant"], 1,
                       "Socrate questionne pour faire accoucher les esprits."),
                    _q("Un syllogisme est :",
                       ["Une opinion personnelle", "Un raisonnement déductif en trois propositions",
                        "Une citation célèbre", "Un dialogue"], 2,
                       "Majeure, mineure, conclusion."),
                    _q("« Ose penser par toi-même » (Sapere aude) est associé à :",
                       ["Kant", "Platon", "Descartes", "Socrate"], 1,
                       "Devise des Lumières reprise par Kant."),
                    _q("Attaquer une personne au lieu de son argument s'appelle :",
                       ["Un sophisme ad hominem", "Un syllogisme", "Une déduction", "Une analogie"], 1,
                       "Le sophisme ad hominem déplace le débat vers la personne."),
                ],
            },
            "exam": {
                "title": "Examen trimestriel — Philosophie",
                "term": "T1",
                "questions": [
                    _q("Platon est l'auteur de :",
                       ["La République", "Le Discours de la méthode", "Les Confessions",
                        "Critique de la raison pure"], 1,
                       "La République est le grand dialogue politique de Platon."),
                    _q("« L'homme est un loup pour l'homme » est une formule de :",
                       ["Hobbes", "Rousseau", "Descartes", "Socrate"], 1,
                       "Hobbes décrit l'état de nature dans le Léviathan."),
                    _q("La philosophie des Lumières prône :",
                       ["Le refus de la raison", "La raison, la critique et la liberté de penser",
                        "L'obéissance aveugle", "Le silence"], 2,
                       "Les Lumières font confiance à la raison critique."),
                    _q("Dans « Tous les hommes sont mortels, Socrate est un homme », la conclusion est :",
                       ["Tous les hommes sont Socrate", "Socrate est mortel", "Socrate est immortel",
                        "Les hommes sont mortels et Socrate aussi, mais sans lien"], 2,
                       "La conclusion découle des deux prémisses."),
                    _q("Une dissertation comporte :",
                       ["Uniquement des citations", "Introduction, développement, conclusion",
                        "Une seule partie", "Un résumé du cours"], 2,
                       "La structure en trois temps est attendue."),
                    _q("Le faux dilemme consiste à :",
                       ["Présenter deux options seulement alors qu'il en existe d'autres",
                        "Citer un auteur", "Définir un mot", "Poser une question ouverte"], 1,
                       "C'est un raisonnement trompeur."),
                ],
            },
        }
    },
}


def ensure_subject_content() -> list[str]:
    """Crée le programme des matières qui n'ont encore aucun cours."""
    from .models import Exercise, Lesson, Module, Option, Question, Subject

    crees: list[str] = []
    for slug, programme in PROGRAMME.items():
        matiere = Subject.query.filter_by(slug=slug).first()
        if matiere is None:
            continue
        deja = Module.query.filter_by(subject_id=matiere.id).count()
        if deja:
            continue        # le fondateur a déjà son propre contenu : on n'ajoute rien

        data = programme["module"]
        module = Module(
            title=data["title"],
            slug=slug + "-cours",
            summary=data["summary"],
            description=data["summary"],
            subject_id=matiere.id,
            level=data.get("level", ""),
            icon=matiere.icon or "book",
            status="published",
            order_index=1,
            estimated_minutes=45,
        )
        db.session.add(module)
        db.session.flush()

        for index, (titre, contenu) in enumerate(data["lessons"], start=1):
            db.session.add(Lesson(
                module_id=module.id, title=titre, content=contenu,
                order_index=index, published=True, estimated_minutes=20,
            ))

        for bloc, kind in ((data["exercise"], "exercise"), (data["exam"], "exam")):
            exercise = Exercise(
                module_id=module.id,
                title=bloc["title"],
                description=bloc.get("description", ""),
                kind=kind,
                published=True,
                term=bloc.get("term"),
                duration_minutes=bloc.get("duration_minutes", 20 if kind == "exam" else 15),
                pass_score=bloc.get("pass_score", 50),
            )
            db.session.add(exercise)
            db.session.flush()
            for position, (enonce, options, bonne, explication) in enumerate(bloc["questions"], start=1):
                question = Question(
                    exercise_id=exercise.id, text=enonce, order_index=position,
                    explanation=explication,
                )
                db.session.add(question)
                db.session.flush()
                for rang, texte in enumerate(options, start=1):
                    db.session.add(Option(question_id=question.id, text=texte,
                                          is_correct=(rang == bonne), order_index=rang))

        crees.append(matiere.slug)

    if crees:
        db.session.commit()
    return crees
