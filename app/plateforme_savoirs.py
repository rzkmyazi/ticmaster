# -*- coding: utf-8 -*-
"""Base de connaissances « la plateforme » — build 1.041.6.

L'assistante ne parle plus seulement du départ en Allemagne : elle répond sur
**Aupairworld Mada** elle-même — son nom, son créateur, ses fonctions, ses
règles, ses limites.

**Aucune fiche n'est inventée** : chaque fonction décrite ici existe réellement
dans l'application, et le test `tests/test_v10416_plateforme.py` vérifie que
chaque route citée répond au cadrage du fichier (route existante, rôle correct).

Règles de rédaction, les mêmes que pour les fiches Allemagne :

* on décrit ce qui **existe**, jamais ce qu'on aimerait avoir ;
* on ne promet aucune fonction « bientôt » ;
* quand quelque chose n'existe pas (pas d'IA générative, pas de GPT), on le dit.

Sources internes relues le 18/11/2026 :
`app/blueprints/*` (294 routes), `app/models.py` (rôles), les gabarits de
navigation de `base.html`, `app/deutsch.py` (parcours A1 → B2), `config.py`.
"""
from __future__ import annotations

#: Date de la dernière relecture des fiches.
MISE_A_JOUR = "2026-11-18"

#: Le nom que l'assistante doit donner d'elle-même, et la réponse à
#: « es-tu GPT / ChatGPT / Claude / une autre IA ? ».
NOM = "Aupairworld Mada"
IDENTITE = (
    "Je suis **Aupairworld Mada**, l'assistante de la plateforme du même nom. "
    "Je ne suis pas ChatGPT, ni GPT, ni Claude, ni Gemini, ni aucun autre modèle de "
    "langage : je suis un moteur de réponse intégré à la plateforme, qui travaille avec "
    "des fiches vérifiées écrites par l'équipe. Je ne génère rien : je retrouve la fiche "
    "qui répond, et je la cite."
)

#: Réponse quand on demande une comparaison ou une bascule vers un autre modèle.
PAS_UN_GPT = (
    "Pour être claire sur ta question : **je ne suis pas GPT**, et je ne peux pas "
    "« parler avec GPT » à ta place. Je n'envoie aucune de tes questions à un service "
    "extérieur, et je ne devine jamais : si une fiche n'existe pas, je le dis."
)

#: Ce que la plateforme est, en une phrase (réutilisée partout).
PRESENTATION = (
    "**Aupairworld Mada** est une plateforme pédagogique malgache. Elle sert deux publics :\n"
    "1. les **élèves** du secondaire, qui suivent les matières du programme (TIC, histoire-"
    "géographie, EPS, anglais, philosophie) avec cours, exercices, devoirs, examens, "
    "bulletins et messagerie ;\n"
    "2. les **candidats au départ en Allemagne**, qui apprennent l'allemand (A1 → B2), "
    "suivent le parcours Au Pair en 9 modules, préparent leur visa et trouvent les "
    "démarches vérifiées."
)

#: Les fiches « plateforme ». Même structure que les fiches Allemagne.
FICHES = [
    # --------------------------------------------------------------- identité
    {
        "cle": "identite",
        "titre": "Qui je suis, et qui est derrière la plateforme",
        # « qui » et « tu » sont trop banals : ils feraient de « Que peux-tu faire ? »
        # une question d'identité. L'identité se détecte par `_parle_de_moi`, qui
        # cherche des tournures entières.
        "mots_cles": ["nom", "appelles", "appelle", "appelez", "assistante", "assistant",
                      "bot", "robot", "ia", "gpt", "chatgpt", "claude", "gemini", "openai",
                      "intelligence", "artificielle", "modele", "createur", "fondateur",
                      "cree", "concu", "concepteur", "equipe", "proprietaire", "responsable"],
        "resume": "Je m'appelle **Aupairworld Mada**. Je suis l'assistante de cette plateforme, "
                  "du même nom qu'elle, et je réponds avec les fiches vérifiées de l'équipe.",
        "identite": True,
        "points_cles": ["Je m'appelle **Aupairworld Mada** — le nom de la plateforme.",
                        "Je ne suis **ni GPT, ni ChatGPT**, ni aucun autre modèle de langage.",
                        "La plateforme est portée par **Aupairworld MADA**, son créateur et "
                        "super administrateur, joignable sur sa page officielle.",
                        "Je ne discute pas avec d'autres IA et je ne transmets rien à l'extérieur."],
        "vigilance": ["Je ne suis pas une IA générale : mes réponses se limitent aux fiches de "
                      "l'équipe.",
                      "Je ne remplace pas un professeur : pour une note ou un devoir, c'est ton "
                      "professeur qui décide."],
        "sources": [],
        "questions_exemples": ["Qui es-tu ?", "Es-tu ChatGPT ?", "Qui a créé cette plateforme ?",
                               "Quel est ton nom ?"],
        "questions_suivantes": ["Que peux-tu faire ?", "Quelles sont les fonctions de la plateforme ?"],
    },
    # ------------------------------------------------------------ présentation
    {
        "cle": "presentation",
        "titre": "Ce qu'est Aupairworld Mada",
        "mots_cles": ["plateforme", "site", "application", "cest", "quoi", "sert", "utilite",
                      "presentation", "mission", "objectif", "but", "pourquoi", "existe",
                      "tic", "master", "aupairworld", "mada", "ecole", "malgache", "madagascar",
                      "ticmaster", "aupairworld mada", "aupairworldmada"],
        "resume": PRESENTATION,
        "points_cles": ["Deux mondes : les **matières scolaires** et le **départ en Allemagne**.",
                        "Tout est en français, avec l'allemand pour le parcours Deutsch.",
                        "Chaque élève a son compte, sa progression et ses résultats."],
        "etapes": "Tu arrives sur l'accueil, tu te connectes, et tu choisis : **Mon espace** "
                  "(tes matières), **Mes cours** (le programme), **Aller en Allemagne** "
                  "(l'allemand et le départ), ou **Battle** (réviser en duel).",
        "sources": [],
        "questions_exemples": ["Qu'est-ce que Aupairworld Mada ?",
                               "À quoi sert cette plateforme ?",
                               "C'est pour qui ?"],
        "questions_suivantes": ["Quelles sont les fonctions de la plateforme ?",
                                "Comment créer un compte ?"],
    },
    # ---------------------------------------------------------------- fonctions
    {
        "cle": "fonctions",
        "titre": "Toutes les fonctions de la plateforme",
        # Ici, l'inventaire complet est la réponse : on ne le tronque jamais.
        "toujours_complet": True,
        "mots_cles": ["fonction", "fonctions", "peut", "faire", "services", "outils", "option",
                      "options", "menu", "possibilites", "disponible", "disponibles", "sert",
                      "propose", "contient", "trouve"],
        "resume": "La plateforme couvre tout le parcours d'un élève, du cours à la note, et tout "
                  "le parcours d'un candidat au départ. Voici l'inventaire réel.",
        "etapes": (
            "**Côté élève** :\n"
            "• **Mes cours** — le catalogue des matières, module par module, avec leçons et "
            "progression enregistrée ;\n"
            "• **Modules d'étude** et **Ressources** — les documents à lire et à télécharger ;\n"
            "• **Exercices** — entraînement corrigé, avec résultat immédiat ;\n"
            "• **Examens trimestriels** — épreuves chronométrées et surveillées ;\n"
            "• **Mes devoirs** — les devoirs donnés par le professeur, à rendre en ligne ;\n"
            "• **Ma progression**, **Mes résultats**, **Mon bulletin**, **Mon historique** ;\n"
            "• **Bibliothèque** — les ouvrages et documents consultables ;\n"
            "• **Emploi du temps** — l'emploi du temps de la classe ;\n"
            "• **Messages** et **Actualités** — la messagerie et le fil de l'établissement ;\n"
            "• **Battle** et **Classement** — réviser en duel et se comparer ;\n"
            "• **Aller en Allemagne** — l'allemand et le départ (voir la fiche dédiée).\n\n"
            "**Côté professeur et administration** : gestion des élèves et des administrateurs, "
            "des cours et des modules, des exercices et des examens, des devoirs, des notes et "
            "des bulletins, des Battle, des annonces, de la bibliothèque, de l'emploi du temps, "
            "des statistiques, du journal d'audit, des sauvegardes et des événements visuels."
        ),
        "points_cles": ["Tout est sur un seul compte : un élève ne voit que ce qui le concerne.",
                        "Les résultats et la progression survivent à la déconnexion."],
        "sources": [],
        "questions_exemples": ["Que peut-on faire sur la plateforme ?",
                               "Quelles sont les fonctions de la plateforme ?",
                               "Quels outils sont disponibles ?"],
        "questions_suivantes": ["Comment voir mes résultats ?", "Qu'est-ce que la Battle ?"],
    },
    # --------------------------------------------------------------- inscription
    {
        "cle": "compte",
        "titre": "Créer un compte et se connecter",
        "mots_cles": ["compte", "inscription", "inscrire", "creer", "connecter", "connexion",
                      "login", "identifiant", "pseudo", "motdepasse", "mot de passe", "passe",
                      "oublie", "oublie", "acces", "ouvrir", "session", "deconnexion",
                      "deconnecter", "acceder", "entrer", "utilisateur", "eleve"],
        "resume": "Un compte est créé par l'établissement : les élèves ne s'inscrivent pas "
                  "eux-mêmes. La connexion se fait avec un identifiant ou un e-mail.",
        "points_cles": ["L'identifiant est fourni par l'administration (les majuscules et les "
                        "accents n'ont pas d'importance).",
                        "En cas d'oubli, la page « Mot de passe oublié » envoie une demande à "
                        "l'administration, qui la valide.",
                        "Le mot de passe se change dans « Paramètres » → « Mot de passe »."],
        "etapes": "Va sur la page de connexion, saisis ton identifiant et ton mot de passe. Si tu "
                  "as perdu ton mot de passe, clique sur « Mot de passe oublié » et suis la "
                  "procédure : l'administration reçoit ta demande et la traite.",
        "vigilance": ["Ne partage jamais ton mot de passe, même avec un camarade.",
                      "Un compte ne s'ouvre pas tout seul : c'est l'administration qui le crée."],
        "sources": [],
        "questions_exemples": ["Comment créer un compte ?", "J'ai oublié mon mot de passe",
                               "Comment me connecter ?"],
        "questions_suivantes": ["Comment changer mon mot de passe ?"],
    },
    # -------------------------------------------------------------------- cours
    {
        "cle": "cours",
        "titre": "Les cours et les matières",
        "mots_cles": ["cours", "matiere", "matieres", "lecon", "lecons", "module", "modules",
                      "programme", "apprendre", "etudier", "tic", "histoire", "geographie",
                      "eps", "anglais", "philosophie", "chapitre", "catalogue"],
        "resume": "Cinq matières au programme : TIC, histoire-géographie, EPS, anglais et "
                  "philosophie. Chaque matière se découpe en modules, et chaque module en leçons.",
        "points_cles": ["Les leçons s'ouvrent au fur et à mesure : il faut finir la précédente.",
                        "La progression est enregistrée à chaque leçon terminée.",
                        "Le parcours allemand a ses propres leçons (A1, A2, B1, B2, Au Pair)."],
        "etapes": "Ouvre « Mes cours », choisis une matière, puis un module. Lis la leçon et "
                  "termine-la pour débloquer la suivante.",
        "sources": [],
        "questions_exemples": ["Quelles matières sont proposées ?",
                               "Comment accéder à mes cours ?",
                               "Pourquoi une leçon est-elle verrouillée ?"],
        "questions_suivantes": ["Comment voir ma progression ?",
                                "Comment faire un exercice ?"],
    },
    # --------------------------------------------------------------- exercices
    {
        "cle": "exercices",
        "titre": "Exercices, examens et devoirs",
        "mots_cles": ["exercice", "exercices", "examen", "examens", "devoir", "devoirs", "quiz",
                      "evaluation", "evaluations", "note", "notes", "rendre", "corrige",
                      "soumettre", "trimestre", "epreuve"],
        "resume": "Trois choses différentes : les **exercices** (entraînement corrigé), les "
                  "**examens trimestriels** (épreuves notées et surveillées) et les **devoirs** "
                  "(travail demandé par le professeur, à rendre en ligne).",
        "points_cles": ["Un exercice se corrige tout de suite : tu vois la bonne réponse.",
                        "Un examen est chronométré et surveillé ; il compte pour la note.",
                        "Un devoir se rend dans un délai : le fichier est déposé sur la plateforme."],
        "vigilance": ["Pendant un examen, quitter la page ou changer de fenêtre est détecté et "
                      "signalé.",
                      "Un devoir rendu en retard peut être refusé par le professeur."],
        "sources": [],
        "questions_exemples": ["Comment faire un exercice ?", "Comment rendre un devoir ?",
                               "Comment se passe un examen ?"],
        "questions_suivantes": ["Comment voir mes résultats ?", "Comment voir mon bulletin ?"],
    },
    # ---------------------------------------------------------------- résultats
    {
        "cle": "resultats",
        "titre": "Résultats, progression, bulletin et classement",
        "mots_cles": ["resultat", "resultats", "progression", "bulletin", "note", "notes",
                      "moyenne", "classement", "historique", "progres", "reussi", "reussite",
                      "score", "points"],
        "resume": "Quatre endroits : **Mes résultats** (chaque épreuve), **Ma progression** "
                  "(ce qui est fait), **Mon bulletin** (les notes du trimestre) et le "
                  "**Classement** (les meilleurs).",
        "points_cles": ["« Ma progression » montre les leçons terminées et celles qui restent.",
                        "« Mon bulletin » rassemble les notes par matière et par trimestre.",
                        "Le classement compare les élèves de la plateforme."],
        "sources": [],
        "questions_exemples": ["Comment voir mes résultats ?", "Où est mon bulletin ?",
                               "Comment voir ma progression ?"],
        "questions_suivantes": ["Comment faire un exercice ?"],
    },
    # -------------------------------------------------------------------- battle
    {
        "cle": "battle",
        "titre": "La Battle : réviser en duel",
        "mots_cles": ["battle", "duel", "defi", "defier", "combat", "jouer", "jeu", "salle",
                      "code", "adversaire", "classement", "allemagne", "gagner"],
        "resume": "La Battle est un duel de questions. Deux arènes : **Battle Étudiants** (sur "
                  "les matières du programme) et **Battle Allemagne** (sur l'allemand).",
        "points_cles": ["On crée une salle, on partage son code, l'adversaire rejoint.",
                        "Les questions et les scores sont calculés par le serveur, pas par le "
                        "navigateur : on ne peut pas tricher.",
                        "Une salle ne change jamais d'arène en cours de route."],
        "etapes": "Ouvre « Battle », choisis ton arène et ton niveau, crée une salle, puis donne "
                  "le code à ton adversaire. La partie démarre quand vous êtes deux.",
        "vigilance": ["La Battle Allemagne respecte ton niveau d'accès : tu ne joues que sur ce "
                      "que tu as le droit de voir."],
        "sources": [],
        "questions_exemples": ["Qu'est-ce que la Battle ?", "Comment jouer en duel ?",
                               "Comment inviter un ami à une Battle ?"],
        "questions_suivantes": ["Comment voir le classement ?"],
    },
    # ----------------------------------------------------------------- allemagne
    {
        "cle": "espace_allemagne",
        "titre": "L'espace « Aller en Allemagne »",
        # Fiche d'entrée : elle décrit l'ESPACE, pas le pays. Les mots trop
        # larges (« allemagne », « visa », « dossier ») sont laissés aux fiches
        # de 1.041.5, qui y répondent mieux.
        "mots_cles": ["espace", "aller en allemagne", "parcours au pair", "deutsch",
                      "parcours", "niveau", "a1", "a2", "b1", "b2", "goethe", "lecon",
                      "onglet", "onglets", "module", "modules"],
        "resume": "C'est un monde à part dans la plateforme : apprendre l'allemand (A1 → B2), le "
                  "parcours **Au Pair** en 9 modules, et les **démarches** (visa, dossier, "
                  "délais) avec des chiffres vérifiés.",
        "points_cles": ["**A1** : 51 leçons ; **A2** : 7 ; **B1** : 5 ; **B2** : 6 ; "
                        "**Au Pair** : 9 modules.",
                        "Les modules Au Pair s'ouvrent à 50 % du niveau A1.",
                        "« Visa & démarches » donne les 15 pièces du dossier et un calendrier.",
                        "« Assistante » (c'est moi) répond sur le départ."],
        "sources": [],
        "questions_exemples": ["Qu'est-ce que l'espace Aller en Allemagne ?",
                               "Combien y a-t-il de leçons d'allemand ?",
                               "Quels sont les onglets de l'espace Allemagne ?"],
        "questions_suivantes": ["Quels documents faut-il pour le visa au-pair ?",
                                "Quel niveau d'allemand faut-il ?"],
    },
    # ------------------------------------------------------------------ social
    {
        "cle": "communication",
        "titre": "Messages, actualités, annonces et notifications",
        "mots_cles": ["message", "messages", "messagerie", "discuter", "parler", "ami",
                      "camarade", "actualite", "actualites", "annonce", "annonces",
                      "notification", "notifications", "fil", "publier", "commenter",
                      "reagir", "story", "stories", "photo"],
        "resume": "Quatre canaux : la **messagerie** privée, les **actualités** (le fil de "
                  "l'établissement), les **annonces** de l'administration et les "
                  "**notifications**.",
        "points_cles": ["La messagerie permet des conversations privées, avec pièces jointes.",
                        "Les actualités acceptent publications, commentaires, réactions et photos.",
                        "Les annonces sont officielles : elles viennent de l'administration."],
        "vigilance": ["Rien n'est anonyme : chaque message est rattaché à un compte.",
                      "Un contenu signalé est examiné par l'administration."],
        "sources": [],
        "questions_exemples": ["Comment envoyer un message ?",
                               "Qui peut voir mes publications ?",
                               "Comment publier une actualité ?"],
        "questions_suivantes": ["Comment modifier mon profil ?"],
    },
    # ------------------------------------------------------------------ profil
    {
        "cle": "profil",
        "titre": "Mon profil et mes paramètres",
        "mots_cles": ["profil", "photo", "avatar", "photo", "parametre", "parametres", "reglage",
                      "reglages", "modifier", "changer", "compte", "theme", "sombre", "clair",
                      "voix", "vitesse", "notification", "preference"],
        "resume": "« Mon profil » sert à modifier son nom et sa photo ; « Paramètres » à régler le "
                  "thème, la lecture vocale et les notifications.",
        "points_cles": ["La photo de profil se change dans « Mon profil » → « Photo ».",
                        "Le thème clair/sombre se règle dans « Paramètres ».",
                        "La voix et la vitesse de lecture de l'allemand se règlent dans "
                        "« Aller en Allemagne » → « Paramètres »."],
        "sources": [],
        "questions_exemples": ["Comment changer ma photo de profil ?",
                               "Comment changer mon mot de passe ?",
                               "Comment activer le mode sombre ?"],
        "questions_suivantes": ["Comment créer un compte ?"],
    },
    # ---------------------------------------------------------------- créativité
    {
        "cle": "creatif",
        "titre": "La Vue créative et les événements visuels",
        "definir_si_seul": True,
        "mots_cles": ["creatif", "creativite", "vue", "visuel", "evenement", "evenements",
                      "theme", "ambiance", "haloween", "halloween", "christmas", "noel",
                      "galaxy", "manga", "gaming", "futuristic", "legend", "bandeau", "fond"],
        "resume": "« Vue créative » est un tableau de bord visuel ; les **événements visuels** "
                  "changent l'ambiance de la plateforme (Halloween, Noël, galaxy, manga…).",
        "points_cles": ["Les univers visuels changent le bandeau et le fond, pas le contenu.",
                        "Ils peuvent être programmés par l'administration.",
                        "La lecture reste la même : c'est décoratif."],
        "sources": [],
        "questions_exemples": ["Qu'est-ce que la Vue créative ?",
                               "Pourquoi le thème a changé ?",
                               "Quels univers visuels existent ?"],
        "questions_suivantes": ["Comment modifier mon profil ?"],
    },
    # --------------------------------------------------------------- prof/admins
    {
        "cle": "professeurs",
        "titre": "Les professeurs et l'administration",
        "mots_cles": ["professeur", "prof", "professeurs", "enseignant", "administrateur",
                      "administrateurs", "admin", "superadmin", "super administrateur", "role",
                      "roles", "permission", "permissions", "gestion", "gerer", "valider",
                      "audit", "sauvegarde", "statistique", "statistiques", "dirige",
                      "direction", "moderateur", "moderation", "inscrit", "membre", "staff",
                      "gere", "administre", "pilote", "responsable du site"],
        "resume": "Trois rôles : **élève**, **administrateur** (professeur) et **super "
                  "administrateur** (le fondateur). Chacun voit un menu différent.",
        "points_cles": ["Le **professeur** gère ses classes, ses cours, ses devoirs et ses notes.",
                        "Le **super administrateur** gère les comptes, les rôles, les sauvegardes "
                        "et le journal d'audit.",
                        "Un élève ne peut pas changer de rôle : c'est réservé au super "
                        "administrateur.",
                        "Chaque action sensible est inscrite au journal d'audit."],
        "vigilance": ["Les permissions sont contrôlées par le serveur, pas seulement par le menu.",
                      "Aucun compte ne se supprime sans identifiant exact."],
        "sources": [],
        "questions_exemples": ["Qui gère la plateforme ?",
                               "Comment devenir professeur ?",
                               "Que peut faire un administrateur ?"],
        "questions_suivantes": ["Qui a créé cette plateforme ?"],
    },
    # ------------------------------------------------------------------ données
    {
        "cle": "donnees",
        "titre": "Mes données et ma confidentialité",
        "mots_cles": ["donnee", "donnees", "confidentialite", "prive", "privee", "securite",
                      "rgpd", "sauvegarde", "stocke", "conserve", "rgpd", "surveille",
                      "surveillance", "cookie", "motdepasse"],
        "resume": "Les données restent sur le serveur de la plateforme. Aucune question posée à "
                  "l'assistante n'est envoyée à un service extérieur.",
        "points_cles": ["L'assistante tourne sur le serveur : rien ne sort vers l'extérieur.",
                        "Les mots de passe sont hachés, jamais stockés en clair.",
                        "Les examens sont surveillés (changement de page, absence de focus)."],
        "vigilance": ["En cas de doute sur tes données, écris à l'administration.",
                      "Un mot de passe partagé met ton compte en danger."],
        "sources": [],
        "questions_exemples": ["Où vont mes données ?", "Est-ce que je suis surveillé ?",
                               "Mes questions sont-elles envoyées à OpenAI ?"],
        "questions_suivantes": ["Qui es-tu ?", "Comment changer mon mot de passe ?"],
    },
    # ------------------------------------------------------------------ limites
    {
        "cle": "limites",
        "titre": "Ce que je ne fais pas",
        "mots_cles": ["limite", "limites", "tricher", "triche", "fraude", "solution",
                      "corrige", "correction", "faire mon devoir", "faire mes devoirs",
                      "faire le devoir", "donne moi la reponse", "repondre a ma place",
                      "donner la note", "ma note"],
        "resume": "Je réponds sur la plateforme, l'allemand et le départ. Je ne fais pas ton "
                  "devoir, je ne donne pas les réponses d'un examen en cours, et je ne décide "
                  "d'aucune note.",
        "points_cles": ["Pendant un examen, je ne donne pas la réponse : ce serait de la fraude.",
                        "Je n'attribue ni note, ni badge, ni permission.",
                        "Pour une décision sur ton dossier, c'est l'administration qui tranche."],
        "vigilance": ["Je préfère dire « je ne sais pas » plutôt qu'inventer.",
                      "Mes réponses s'appuient sur des fiches vérifiées et datées."],
        "sources": [],
        "questions_exemples": ["Peux-tu faire mon devoir ?", "Peux-tu me donner la note ?",
                               "Tu réponds à toutes les questions ?"],
        "questions_suivantes": ["Que peux-tu faire ?", "Qui es-tu ?"],
    },
    # ------------------------------------------------------------------- contact
    {
        "cle": "contact",
        "titre": "Joindre l'équipe et suivre la plateforme",
        "mots_cles": ["contact", "contacter", "joindre", "ecrire", "signaler", "bug", "probleme",
                      "erreur", "panne", "support", "aide", "facebook", "page", "officiel",
                      "adresse", "telephone", "mail", "email"],
        "resume": "Pour un problème de compte, une note ou un contenu, c'est l'administration ou "
                  "ton professeur qu'il faut joindre — pas moi. La page officielle Aupairworld "
                  "MADA est sur Facebook.",
        "points_cles": ["Compte, mot de passe, note : l'administration.",
                        "Devoir, classe, matière : ton professeur.",
                        "Une question sur le départ en Allemagne : moi, ou la page « Visa & "
                        "démarches »."],
        "sources": [],
        "questions_exemples": ["Comment contacter l'administration ?",
                               "J'ai trouvé un bug, que faire ?",
                               "Où est la page officielle ?"],
        "questions_suivantes": ["Comment créer un compte ?"],
    },
]

# Contrôles au chargement : une fiche incomplète se voit tout de suite.
for _f in FICHES:
    assert _f["cle"] and _f["titre"] and _f["resume"], _f.get("cle")
    assert _f["mots_cles"], _f["cle"]
    assert _f["questions_exemples"], _f["cle"]
assert len({_f["cle"] for _f in FICHES}) == len(FICHES)
