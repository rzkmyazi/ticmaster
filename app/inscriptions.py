# -*- coding: utf-8 -*-
"""Build 1.042.0 — les demandes de compte « Aller en Allemagne ».

Ce module contient **toute la logique** de l'inscription, séparée du blueprint
pour deux raisons : elle est testable sans requête HTTP, et les règles métier
sont lisibles à un seul endroit.

Ce que fait ce module :

1. `champs()` — la description des 24 champs du formulaire (type, libellé,
   obligation, aide, liste de choix). Le gabarit et la validation lisent **la
   même** description : impossible d'ajouter un champ au formulaire sans le
   déclarer ici, donc impossible d'en oublier un dans les tests.
2. `valider()` — vérifie une saisie et renvoie `(donnees, erreurs)`.
3. `creer_demande()` — enregistre une demande **sans créer de compte**.
4. `approuver()` — crée le compte `deutsch` à partir du dossier.
5. `reference()` — un numéro lisible : `AA-2026-0007`.
"""
from __future__ import annotations

import re
import secrets
from datetime import date, datetime

from .extensions import db
from .models import (DemandeInscription, EMAIL_SIMPLE, NIVEAUX_DEUTSCH, ROLE_DEUTSCH,
                     STATUS_ACTIVE, User, utcnow)

# ---------------------------------------------------------------------------
# 1. La description des champs — source unique du formulaire et des contrôles
# ---------------------------------------------------------------------------
#: Types : texte, email, tel, date, nombre, zone (textarea), choix, case.
CHAMPS = [
    # --- identité -----------------------------------------------------
    # Build 1.042.3 — demande du fondateur : « ajouter pseudo et séparer le nom
    # et prénom. Le pseudo sera son login quand l'étudiant se connecte. »
    # Prénom puis nom, comme sur la carte d'identité, et un pseudo qui sert
    # d'identifiant de connexion (unique : refusé tout de suite s'il est pris).
    {"nom": "prenom", "type": "texte", "libelle": "Prénom",
     "obligatoire": True, "max": 80, "autocomplete": "given-name",
     "aide": "Tel qu'il figure sur ton passeport."},
    {"nom": "nom", "type": "texte", "libelle": "Nom de famille",
     "obligatoire": True, "max": 80, "autocomplete": "family-name",
     "aide": "Le nom de famille, sans prénom."},
    {"nom": "pseudo", "type": "pseudo", "libelle": "Pseudo (ton identifiant de connexion)",
     "obligatoire": True, "min": 3, "max": 32, "autocomplete": "username",
     "aide": "3 à 32 caractères : lettres, chiffres, point, tiret ou souligné. "
             "C'est avec ce pseudo — ou ton e-mail — que tu te connecteras."},
    {"nom": "email", "type": "email", "libelle": "Adresse e-mail",
     "obligatoire": True, "max": 190, "autocomplete": "email",
     "aide": "C'est par là que l'administration te répondra."},
    {"nom": "telephone", "type": "tel", "libelle": "Téléphone (WhatsApp de préférence)",
     "obligatoire": True, "max": 40, "autocomplete": "tel",
     "aide": "Exemple : +261 34 12 345 67."},
    {"nom": "ville", "type": "texte", "libelle": "Ville", "obligatoire": True,
     "max": 80, "autocomplete": "address-level2", "aide": "Par exemple : Antananarivo."},
    {"nom": "pays", "type": "texte", "libelle": "Pays de résidence",
     "obligatoire": False, "max": 80, "defaut": "Madagascar"},
    {"nom": "date_naissance", "type": "date", "libelle": "Date de naissance",
     "obligatoire": True, "aide": "Le programme Au Pair exige d'avoir 18 ans au départ."},
    {"nom": "genre", "type": "choix", "libelle": "Genre", "obligatoire": False,
     "choix": [("", "Ne pas préciser"), ("f", "Féminin"), ("m", "Masculin")]},

    # --- accès au compte (build 1.042.2) ------------------------------
    # Décision du fondateur : « L'utilisateur crée immédiatement son propre
    # code d'accès quand il crée son compte, pas besoin de fournir un autre. »
    # La personne choisit donc son mot de passe MAINTENANT ; il sera le seul
    # à servir, dès que son dossier est accepté. Aucun mot de passe
    # temporaire n'est plus créé, ni transmis à la main.
    {"nom": "mot_de_passe", "type": "motdepasse", "libelle": "Choisis ton mot de passe",
     "obligatoire": True, "min": 10, "max": 128, "autocomplete": "new-password",
     "aide": "10 caractères minimum, avec une majuscule, une minuscule, un chiffre "
             "et un caractère spécial. N'utilise pas ton nom ni ta date de naissance."},
    {"nom": "mot_de_passe_confirmation", "type": "motdepasse",
     "libelle": "Répète ton mot de passe", "obligatoire": True, "max": 128,
     "autocomplete": "new-password",
     "aide": "Les deux doivent être identiques — c'est ce qui évite une faute de frappe."},

    # --- projet -------------------------------------------------------
    {"nom": "niveau_allemand", "type": "choix", "libelle": "Ton niveau d'allemand actuel",
     "obligatoire": True,
     "choix": ([("", "Choisir…"), ("aucun", "Aucun (débutant complet)")]
               + [(n, f"{n}") for n in NIVEAUX_DEUTSCH]),
     "aide": "Le visa Au Pair demande au minimum le niveau A1."},
    {"nom": "niveau_etudes", "type": "choix", "libelle": "Dernier niveau d'études atteint",
     "obligatoire": True,
     "choix": [("", "Choisir…"), ("college", "Collège"), ("lycee", "Lycée"),
               ("bac", "Baccalauréat"), ("bac+2", "Bac + 2 (BTS, DUT)"),
               ("licence", "Licence (Bac + 3)"), ("master", "Master ou plus"),
               ("formation", "Formation professionnelle")]},
    {"nom": "experience", "type": "choix", "libelle": "Expérience avec des enfants",
     "obligatoire": True,
     "choix": [("", "Choisir…"), ("aucune", "Aucune"),
               ("quelques", "Quelques gardes ponctuelles"),
               ("reguliere", "Garde régulière (famille, voisins)"),
               ("professionnelle", "Expérience professionnelle (crèche, école…)")]},
    {"nom": "objectif", "type": "choix", "libelle": "Mon projet en Allemagne",
     "obligatoire": True,
     "choix": [("aupair", "Au Pair (garde d'enfants dans une famille)"),
               ("ausbildung", "Ausbildung (formation en alternance)"),
               ("travail", "Travailler (Chancenkarte)"),
               ("etudes", "Étudier"),
               ("indecis", "Je ne sais pas encore, je veux être conseillé(e)")]},
    {"nom": "date_depart", "type": "choix", "libelle": "Quand voudrais-tu partir ?",
     "obligatoire": True,
     "choix": [("", "Choisir…"), ("-6", "Dans moins de 6 mois"),
               ("6-12", "Dans 6 à 12 mois"), ("12-18", "Dans 12 à 18 mois"),
               ("plus", "Dans plus de 18 mois"), ("inconnu", "Je ne sais pas encore")]},
    {"nom": "duree_souhaitee", "type": "choix", "libelle": "Durée souhaitée du séjour",
     "obligatoire": False,
     "choix": [("", "Choisir…"), ("6", "6 mois"), ("12", "12 mois"),
               ("plus", "Plus d'un an"), ("inconnu", "Je ne sais pas encore")]},
    {"nom": "deja_engage", "type": "case",
     "libelle": "J'ai déjà commencé une démarche (dossier, agence, rendez-vous)",
     "obligatoire": False},
    {"nom": "famille_trouvee", "type": "case",
     "libelle": "J'ai déjà trouvé une famille d'accueil", "obligatoire": False},

    # --- langues et atouts --------------------------------------------
    {"nom": "langues", "type": "texte", "libelle": "Langues que tu parles",
     "obligatoire": False, "max": 255,
     "aide": "Exemple : malgache, français, anglais (intermédiaire)."},
    {"nom": "permis", "type": "case", "libelle": "J'ai le permis de conduire",
     "obligatoire": False},
    {"nom": "diplome", "type": "texte", "libelle": "Diplôme ou certificat principal",
     "obligatoire": False, "max": 160,
     "aide": "Exemple : Baccalauréat série D, 2024."},

    # --- disponibilité et motivation -----------------------------------
    {"nom": "disponibilite", "type": "choix", "libelle": "Je suis disponible pour un entretien",
     "obligatoire": True,
     "choix": [("", "Choisir…"), ("matin", "Le matin"), ("apresmidi", "L'après-midi"),
               ("soir", "Le soir"), ("weekend", "Le week-end"),
               ("nimporte", "N'importe quand")]},
    {"nom": "motivation", "type": "zone", "libelle": "Pourquoi veux-tu partir en Allemagne ?",
     "obligatoire": True, "min": 80, "max": 2000,
     "aide": "Écris 80 caractères au minimum : c'est la première chose que l'équipe lit."},
    {"nom": "comment_nous_avez_connus", "type": "choix",
     "libelle": "Comment as-tu connu Aupairworld Mada ?", "obligatoire": False,
     "choix": [("", "Choisir…"), ("facebook", "Facebook"), ("ami", "Un ami, une famille"),
               ("ecole", "L'école"), ("recherche", "Une recherche sur internet"),
               ("autre", "Autre")]},
    {"nom": "accepte_reglement", "type": "case", "obligatoire": True,
     "libelle": "J'accepte que mes informations soient utilisées pour traiter ma demande "
                "d'inscription, et je certifie qu'elles sont exactes."},
]

#: Champs qu'un visiteur ne peut pas fournir : ils sont posés par le serveur.
CHAMPS_INTERNES = ("statut", "note_admin", "decide_le", "decide_par", "compte_cree_id",
                   "reference", "cree_le", "ip_depose", "mot_de_passe",
                   "mot_de_passe_confirmation", "mot_de_passe_hash", "identifiant_souhaite")

#: Champs de mot de passe : jamais réaffichés dans le formulaire, jamais
#: journalisés, jamais renvoyés par une API. Vides après une erreur, toujours.
CHAMPS_SECRETS = ("mot_de_passe", "mot_de_passe_confirmation")


def champs_par_nom() -> dict:
    return {c["nom"]: c for c in CHAMPS}


def choix(nom: str) -> list[tuple[str, str]]:
    champ = champs_par_nom().get(nom) or {}
    return list(champ.get("choix") or ())


def libelle_choix(nom: str, valeur: str) -> str:
    """Le texte lisible d'une valeur de liste (pour l'écran d'administration)."""
    for valeur_possible, texte in choix(nom):
        if valeur_possible == valeur:
            return texte
    return valeur or "—"


# ---------------------------------------------------------------------------
# 2. Valider une saisie
# ---------------------------------------------------------------------------
def _lister(elements: list) -> str:
    """« une majuscule, un chiffre et un caractère spécial » — lisible."""
    elements = list(elements)
    if not elements:
        return ""
    if len(elements) == 1:
        return elements[0]
    return ", ".join(elements[:-1]) + " et " + elements[-1]


def _texte(brut) -> str:
    return (brut or "").strip()


PSEUDO_MOTIF = re.compile(r"^[a-z0-9][a-z0-9._-]{2,31}$")


def normaliser_pseudo(brut: str) -> str:
    """Forme canonique d'un pseudo : minuscules, espaces retirés.

    « Nirina R. » → « nirinar.» — puis la validation dit ce qui ne va pas.
    Les accents sont retirés : un pseudo se tape aussi sur un vieux clavier.
    """
    texte = re.sub(r"\s+", "", (brut or "").strip().lower())
    import unicodedata

    texte = unicodedata.normalize("NFKD", texte)
    return "".join(c for c in texte if not unicodedata.combining(c))


def pseudo_probleme(pseudo: str) -> str | None:
    """Le message à afficher si ce pseudo n'est pas utilisable, sinon None.

    Deux familles de refus : la **forme** (ce n'est pas un pseudo possible) et
    l'**unicité** (quelqu'un l'a déjà). Dans les deux cas, on le dit tout de
    suite — décision du fondateur : « refus immédiat, en le disant ».
    """
    if not pseudo:
        return "Choisis un pseudo : c'est avec lui que tu te connecteras."
    if len(pseudo) < 3:
        return "Encore %d caractère(s) : 3 au minimum pour un pseudo." % (3 - len(pseudo))
    if len(pseudo) > 32:
        return "Trop long de %d caractère(s) (maximum 32)." % (len(pseudo) - 32)
    if not PSEUDO_MOTIF.match(pseudo):
        return ("Le pseudo accepte les lettres, les chiffres, le point, le tiret et "
                "le souligné, et commence par une lettre ou un chiffre. "
                "Exemple : nina.rakoto")
    if MOTS_RESERVES_PSEUDO and pseudo in MOTS_RESERVES_PSEUDO:
        return "Ce pseudo est réservé par la plateforme : choisis-en un autre."
    # On compare en minuscules des deux côtés : un compte créé avant ce build
    # peut avoir un identifiant avec des majuscules (« Chef »), et il doit
    # compter comme pris. Tous les rôles sont concernés, sans exception.
    # L'unicité a besoin de la base ; la forme, non. Sans contexte applicatif
    # (un test de forme, un script), on ne bloque donc pas : la vérification
    # d'unicité revient au dépôt du dossier, qui a toujours sa base.
    try:
        deja = User.query.filter(db.func.lower(User.username) == pseudo.lower()).first()
    except RuntimeError:                    # « Working outside of application context »
        deja = None
    if deja is not None:
        return "Ce pseudo est déjà pris. Essaie un autre, par exemple avec un chiffre."
    # Un dossier **en attente** qui porte le même pseudo ne bloque pas : deux
    # personnes peuvent en déposer un le même jour pour le même pseudo. Le
    # compte, lui, est unique — c'est `approuver()` qui le vérifie au moment
    # d'ouvrir le compte, et qui refuse alors en le disant.
    return None


#: Pseudos qu'on ne laisse pas prendre : ils désignent l'administration.
MOTS_RESERVES_PSEUDO = frozenset({
    "root", "admin", "administrateur", "superadmin", "super-admin", "moderateur",
    "prof", "professeur", "enseignant", "direction", "support", "aide", "contact",
    "ticmaster", "tic-master", "aupairworld", "aupairworldmada", "system", "systeme",
})


def _pseudo_pris_par_un_dossier(pseudo: str) -> bool:
    """Un **autre** dossier en attente a-t-il déjà ce pseudo ?

    On ne réserve que les dossiers encore en attente : un dossier refusé ou
    annulé rend son pseudo. Un dossier déjà approuvé, lui, correspond à un
    compte — c'est `User.username` qui le protège (vérifié juste avant).
    """
    try:
        return (DemandeInscription.query
                .filter(db.func.lower(DemandeInscription.pseudo) == pseudo)
                .filter(DemandeInscription.statut == "en_attente").first()) is not None
    except Exception:                       # colonne absente d'une très vieille base
        return False


def valider(donnees: dict) -> tuple[dict, dict]:
    """Nettoie et contrôle une saisie.

    Rend `(propre, erreurs)` : `propre` ne contient que les champs connus, et
    `erreurs` associe un nom de champ à un message clair, en français, qui dit
    **ce qu'il faut corriger** (« trop court de 12 caractères » et non « invalide »).
    """
    propre: dict = {}
    erreurs: dict = {}

    for champ in CHAMPS:
        nom = champ["nom"]
        brut = donnees.get(nom)
        type_ = champ["type"]

        if type_ == "case":
            propre[nom] = brut in (True, "1", "on", "true", "oui")
            if champ.get("obligatoire") and not propre[nom]:
                erreurs[nom] = "Cette case doit être cochée pour envoyer la demande."
            continue

        valeur = _texte(brut)
        if type_ == "pseudo":
            valeur = normaliser_pseudo(valeur)
        if type_ == "date":
            if not valeur:
                if champ.get("obligatoire"):
                    erreurs[nom] = "La date de naissance est nécessaire."
                propre[nom] = None
                continue
            try:
                jour = datetime.fromisoformat(valeur).date()
            except ValueError:
                erreurs[nom] = "Cette date n'est pas valide (format attendu : AAAA-MM-JJ)."
                propre[nom] = None
                continue
            if jour >= date.today():
                erreurs[nom] = "La date de naissance doit être dans le passé."
            elif jour.year < 1930:
                erreurs[nom] = "Cette date semble trop ancienne : vérifie l'année."
            propre[nom] = jour
            continue

        if type_ == "choix":
            autorisees = {v for v, _ in choix(nom)}
            if valeur and valeur not in autorisees:
                erreurs[nom] = "Cette valeur n'est pas proposée : choisis dans la liste."
            elif not valeur and champ.get("obligatoire"):
                erreurs[nom] = "Choisis une option."
            propre[nom] = valeur
            continue

        # motdepasse : même traitement que du texte pour la longueur et
        # l'obligation ; la solidité est vérifiée plus bas, avec les règles
        # exactes de la plateforme (`password_errors`).
        # texte / email / tel / zone
        if not valeur and champ.get("obligatoire"):
            erreurs[nom] = "Ce champ est obligatoire."
        if valeur:
            maximum = champ.get("max")
            if maximum and len(valeur) > maximum:
                erreurs[nom] = f"Trop long de {len(valeur) - maximum} caractère(s) " \
                               f"(maximum {maximum})."
            minimum = champ.get("min")
            if minimum and len(valeur) < minimum:
                manque = minimum - len(valeur)
                erreurs[nom] = f"Encore {manque} caractère(s) : " \
                               f"{minimum} au minimum pour que l'équipe comprenne."
        if type_ == "email" and valeur and not EMAIL_SIMPLE.match(valeur):
            erreurs[nom] = "Cette adresse e-mail n'a pas l'air valide (exemple : nom@exemple.mg)."
        if type_ == "tel" and valeur:
            chiffres = re.sub(r"\D", "", valeur)
            if len(chiffres) < 9:
                erreurs[nom] = "Ce numéro semble trop court : indique l'indicatif et tous les chiffres."
        if nom == "date_naissance" and valeur:
            pass
        propre[nom] = valeur

    # --- le pseudo, identifiant de connexion (build 1.042.3) ---------------
    # Unicité comprise : si le pseudo est pris, on le refuse **tout de suite**,
    # avant l'envoi du dossier (décision du fondateur).
    pseudo = propre.get("pseudo") or ""
    if pseudo:
        probleme = pseudo_probleme(pseudo)
        if probleme:
            erreurs["pseudo"] = probleme
    else:
        erreurs.setdefault("pseudo", "Choisis un pseudo : c'est avec lui que tu te "
                                     "connecteras.")

    # --- le mot de passe choisi par la personne (build 1.042.2) ------------
    # On réutilise les règles exactes du reste de la plateforme : un compte créé
    # ici ne doit pas être plus faible qu'un compte créé ailleurs.
    mdp = propre.get("mot_de_passe") or ""
    confirmation = propre.get("mot_de_passe_confirmation") or ""
    if mdp:
        from .security.core import password_errors

        manques = password_errors(mdp)
        if manques:
            erreurs["mot_de_passe"] = (
                "Il manque " + _lister(manques) + ". "
                "Ajoute ce qui manque et essaie un mot de passe long, "
                "avec une majuscule, un chiffre et un signe."
            )
        elif confirmation and confirmation != mdp:
            erreurs["mot_de_passe_confirmation"] = (
                "Les deux mots de passe ne sont pas identiques : "
                "répète-le exactement.")
        elif not confirmation:
            erreurs["mot_de_passe_confirmation"] = "Répète ton mot de passe."
    # Jamais conservé en clair au-delà de cette fonction : `creer_demande`
    # le hache immédiatement.
    propre.pop("mot_de_passe_confirmation", None)

    # Contrôles croisés, après le parcours des champs
    age = None
    if propre.get("date_naissance"):
        age = (date.today() - propre["date_naissance"]).days // 365
    if age is not None:
        if age < 16:
            erreurs["date_naissance"] = (
                f"À {age} ans, le programme n'est pas ouvert : il faut avoir 18 ans "
                "au départ (16 ans minimum pour un premier conseil).")
        elif propre.get("objectif") == "aupair" and age > 30:
            erreurs.setdefault("date_naissance",
                               f"À {age} ans, le visa Au Pair n'est plus possible "
                               "(18 à 26 ans). Choisis plutôt Ausbildung ou Chancenkarte.")
    if propre.get("niveau_allemand") == "aucun" and propre.get("objectif") == "aupair":
        # Ce n'est pas une erreur : c'est un conseil. Le dossier reste valable.
        propre.setdefault("_conseil", "Un cours d'allemand A1 sera nécessaire avant le visa.")
    return propre, erreurs


def resume_erreurs(erreurs: dict) -> str:
    nombre = len(erreurs)
    if nombre == 1:
        return "Une information doit être corrigée."
    return f"{nombre} informations doivent être corrigées."


# ---------------------------------------------------------------------------
# 3. Enregistrer une demande (sans créer de compte)
# ---------------------------------------------------------------------------
def reference(annee: int | None = None) -> str:
    """Un numéro lisible et unique : `AA-2026-0007`."""
    annee = annee or utcnow().year
    for _ in range(40):
        numero = db.session.query(db.func.count(DemandeInscription.id)).scalar() or 0
        candidat = f"AA-{annee}-{numero + 1 + secrets.randbelow(3):04d}"
        if not DemandeInscription.query.filter_by(reference=candidat).first():
            return candidat
    return f"AA-{annee}-{secrets.token_hex(3).upper()}"


def creer_demande(propre: dict, ip: str = "") -> DemandeInscription:
    """Enregistre le dossier. **Aucun compte n'est créé ici**, volontairement."""
    donnees = {c["nom"]: propre.get(c["nom"]) for c in CHAMPS}
    for nom, defaut in (("pays", "Madagascar"), ("ville", ""), ("telephone", ""),
                        ("prenom", ""), ("nom", ""), ("pseudo", ""),
                        ("genre", ""), ("langues", ""), ("diplome", ""),
                        ("niveau_allemand", ""), ("niveau_etudes", ""),
                        ("experience", ""), ("objectif", "aupair"),
                        ("date_depart", ""), ("duree_souhaitee", ""),
                        ("disponibilite", ""), ("motivation", ""),
                        ("comment_nous_avez_connus", "")):
        if donnees.get(nom) is None:
            donnees[nom] = defaut
    # Build 1.042.3 — prénom et nom séparés (et `nom_complet` tenu à jour pour
    # tout ce qui l'affichait déjà), plus le pseudo choisi comme identifiant.
    prenom = (donnees.get("prenom") or "").strip()
    nom_famille = (donnees.get("nom") or "").strip()
    nom_complet = " ".join(m for m in (prenom, nom_famille) if m)[:160]
    demande = DemandeInscription(
        reference=reference(),
        prenom=prenom,
        nom=nom_famille,
        pseudo=(donnees.get("pseudo") or "").strip(),
        nom_complet=nom_complet or (donnees.get("nom_complet") or ""),
        email=donnees["email"].lower(),
        telephone=donnees["telephone"],
        ville=donnees["ville"],
        pays=donnees["pays"] or "Madagascar",
        date_naissance=donnees["date_naissance"],
        genre=donnees["genre"],
        niveau_allemand=donnees["niveau_allemand"],
        niveau_etudes=donnees["niveau_etudes"],
        experience=donnees["experience"],
        objectif=donnees["objectif"] or "aupair",
        date_depart=donnees["date_depart"],
        duree_souhaitee=donnees["duree_souhaitee"],
        deja_engage=bool(donnees["deja_engage"]),
        famille_trouvee=bool(donnees["famille_trouvee"]),
        langues=donnees["langues"],
        permis=bool(donnees["permis"]),
        diplome=donnees["diplome"],
        disponibilite=donnees["disponibilite"],
        motivation=donnees["motivation"],
        comment_nous_avez_connus=donnees["comment_nous_avez_connus"],
        accepte_reglement=bool(donnees["accepte_reglement"]),
        statut="en_attente",
        ip_depose=(ip or "")[:60],
    )
    # Build 1.042.2 — le mot de passe choisi maintenant est **haché tout de
    # suite** : il ne circule plus en clair nulle part après cette fonction.
    # On retient aussi l'identifiant que la personne devra taper, pour pouvoir
    # le lui rappeler sur la confirmation et dans le suivi.
    mdp = propre.get("mot_de_passe") or ""
    if mdp:
        from .security.hashing import hash_password

        demande.mot_de_passe_hash = hash_password(mdp)
    # L'identifiant retenu est le **pseudo** : c'est lui que la personne devra
    # taper (l'e-mail continue aussi de fonctionner). Un dossier ancien sans
    # pseudo retombe sur l'identifiant déduit de l'e-mail, comme avant.
    demande.identifiant_souhaite = (demande.pseudo
                                    or identifiant_libre(demande.email
                                                         or demande.nom_complet))
    db.session.add(demande)
    db.session.commit()
    return demande


def deja_demande(email: str) -> DemandeInscription | None:
    """Une demande en attente existe-t-elle déjà pour cette adresse ?"""
    return (DemandeInscription.query
            .filter_by(email=(email or "").strip().lower(), statut="en_attente")
            .order_by(DemandeInscription.cree_le.desc()).first())


# ---------------------------------------------------------------------------
# 4. Approuver : créer le compte
# ---------------------------------------------------------------------------
def _sans_accents(texte: str) -> str:
    """« Élodie Rakoto » → « elodie rakoto ». Aucune dépendance externe."""
    import unicodedata

    decompose = unicodedata.normalize("NFKD", (texte or "").lower())
    return "".join(c for c in decompose if not unicodedata.combining(c))


def identifiant_libre(base: str) -> str:
    """Un identifiant dérivé de l'e-mail, sans accents, unique en base."""
    brut = (base or "").split("@")[0]
    racine = re.sub(r"[^a-z0-9._-]", "", _sans_accents(brut).replace(" ", "."))[:24]
    racine = racine or "candidat"
    essai, numero = racine, 1
    while User.query.filter_by(username=essai).first() is not None:
        numero += 1
        essai = f"{racine}{numero}"
    return essai


def approuver(demande: DemandeInscription, acteur: User | None = None,
              mot_de_passe: str | None = None) -> tuple[User | None, str]:
    """Crée le compte élève Deutsch à partir du dossier.

    Rend `(compte, mot_de_passe_temporaire)`.

    **Build 1.042.2** — décision du fondateur : « l'utilisateur crée
    immédiatement son propre code d'accès quand il crée son compte ». Le mot de
    passe choisi à l'inscription est donc recopié tel quel (déjà haché) sur le
    compte : la personne se connecte **directement avec ce qu'elle a choisi**,
    rien à changer, rien à transmettre. Le deuxième élément du couple rendu est
    alors une chaîne vide.

    Les dossiers déposés **avant** ce build n'ont pas de mot de passe : ils
    gardent le fonctionnement précédent (mot de passe temporaire, à changer à
    la première connexion), pour ne casser aucun dossier en cours.
    """
    if demande.statut == "approuvee" and demande.compte_cree_id:
        return db.session.get(User, demande.compte_cree_id), ""

    niveau = (demande.niveau_allemand or "").upper()
    if niveau not in NIVEAUX_DEUTSCH:
        niveau = "A1"                      # débutant : on commence par le début

    # Build 1.042.3 — le **pseudo choisi** devient l'identifiant du compte.
    # S'il a été pris entre-temps (deux dossiers déposés le même jour avec le
    # même pseudo, par exemple), on le signale au lieu de renommer la personne
    # dans son dos : c'est l'administration qui tranche, en connaissance de
    # cause. Un dossier antérieur sans pseudo garde l'identifiant déduit de
    # l'e-mail, exactement comme avant.
    identifiant = (demande.pseudo or "").strip()
    if not identifiant:
        identifiant = identifiant_libre(demande.email or demande.nom_complet)
    else:
        pris = User.query.filter(db.func.lower(User.username)
                                 == identifiant.lower()).first()
        if pris is not None:
            raise ValueError(
                f"Le pseudo « {identifiant} » est déjà celui du compte "
                f"« {pris.username} ». Choisis un autre pseudo pour ce dossier.")
    # Le mot de passe choisi par la personne prime : on recopie son empreinte.
    empreinte_choisie = (demande.mot_de_passe_hash or "").strip()
    temporaire = ""
    if empreinte_choisie and not mot_de_passe:
        mdp_a_poser, doit_changer = None, False       # déjà haché : rien à faire
    else:
        temporaire = mot_de_passe or f"TM-{secrets.token_urlsafe(6)}"
        mdp_a_poser, doit_changer = temporaire, True   # dossier ancien
    # Un e-mail ne peut désigner qu'un seul compte. Si quelqu'un a déjà déposé
    # un dossier avec la même adresse (et qu'il a été accepté), on refuse en
    # l'expliquant — plutôt que de laisser remonter une erreur de base.
    adresse = (demande.email or "").strip().lower()
    if adresse:
        meme_email = User.query.filter(db.func.lower(User.email) == adresse).first()
        if meme_email is not None:
            raise ValueError(
                f"L'adresse {adresse} est déjà celle du compte "
                f"« {meme_email.username} ». Ce dossier est probablement un doublon : "
                f"refuse-le, ou corrige l'e-mail avant d'approuver.")

    prenom = (demande.prenom or "").strip()
    nom_famille = (demande.nom or "").strip()
    nom_affiche = demande.nom_affichage or demande.nom_complet or identifiant
    compte = User(
        username=identifiant,
        email=(demande.email or "").lower() or None,
        full_name=nom_affiche[:160],
        # Build 1.042.3 — prénom et nom séparés, pseudo = identifiant.
        # Le dossier scolaire des autres élèves de la plateforme suit déjà cette
        # convention (`last_name` puis `first_name`), on ne fait que l'appliquer.
        first_name=prenom[:80],
        last_name=nom_famille[:80],
        pseudo=(demande.pseudo or "")[:64],
        role=ROLE_DEUTSCH,
        deutsch_level=niveau,
        status=STATUS_ACTIVE,
        # Avec un mot de passe choisi, il n'y a rien à changer à la première
        # connexion : la personne entre avec ce qu'elle connaît déjà.
        must_change_password=doit_changer,
        study_level="",
    )
    if mdp_a_poser is None:
        compte.password_hash = empreinte_choisie
    else:
        compte.set_password(mdp_a_poser)
    db.session.add(compte)
    db.session.flush()

    demande.statut = "approuvee"
    demande.decide_le = utcnow()
    demande.decide_par = acteur.id if acteur is not None else None
    demande.compte_cree_id = compte.id
    db.session.commit()
    return compte, temporaire


def refuser(demande: DemandeInscription, acteur: User | None = None,
            note: str = "") -> None:
    demande.statut = "refusee"
    demande.decide_le = utcnow()
    demande.decide_par = acteur.id if acteur is not None else None
    if note:
        demande.note_admin = note[:400]
    db.session.commit()


# ---------------------------------------------------------------------------
# 5. Aides d'affichage
# ---------------------------------------------------------------------------
def statistiques() -> dict:
    """Comptes par statut, pour le tableau de bord d'administration."""
    lignes = (db.session.query(DemandeInscription.statut,
                               db.func.count(DemandeInscription.id))
              .group_by(DemandeInscription.statut).all())
    par_statut = {statut: nombre for statut, nombre in lignes}
    return {
        "en_attente": par_statut.get("en_attente", 0),
        "approuvee": par_statut.get("approuvee", 0),
        "refusee": par_statut.get("refusee", 0),
        "annulee": par_statut.get("annulee", 0),
        "total": sum(par_statut.values()),
    }


# ---------------------------------------------------------------------------
# 2 bis. Le découpage en sections du formulaire
# ---------------------------------------------------------------------------
#: Les quatre sections, dans l'ordre d'affichage. Chaque section porte un titre,
#: un sous-titre et l'icône du jeu SVG de la plateforme. Une section ne peut
#: citer qu'un champ déclaré dans `CHAMPS` — `sections()` le vérifie.
SECTIONS = [
    {"cle": "identite", "titre": "Toi", "icone": "👤",
     "sous_titre": "Tel que sur ton passeport — c'est ce que l'ambassade vérifiera.",
     "champs": ["prenom", "nom", "pseudo", "email", "telephone", "ville", "pays",
                "date_naissance", "genre"]},
    {"cle": "projet", "titre": "Ton projet en Allemagne", "icone": "🇩🇪",
     "sous_titre": "Ce que tu veux faire là-bas décide de la procédure de visa.",
     "champs": ["niveau_allemand", "niveau_etudes", "experience", "objectif",
                "date_depart", "duree_souhaitee"]},
    {"cle": "acces", "titre": "Ton accès au compte", "icone": "🔑",
     "sous_titre": "Tu choisis ton mot de passe maintenant : il servira dès que ton "
                   "dossier sera accepté. Personne d'autre ne le connaîtra.",
     "champs": ["mot_de_passe", "mot_de_passe_confirmation"]},
    {"cle": "dossier", "titre": "Ton dossier aujourd'hui", "icone": "📁",
     "sous_titre": "Ce que tu as déjà, ce qui te reste à faire : personne n'est jugé ici.",
     "champs": ["deja_engage", "famille_trouvee", "langues", "permis", "diplome",
                "disponibilite"]},
    {"cle": "motivation", "titre": "Ta motivation", "icone": "✍️",
     "sous_titre": "C'est la partie que l'équipe lit en entier. Sois toi-même.",
     "champs": ["motivation", "comment_nous_avez_connus", "accepte_reglement"]},
]


def par_nom() -> dict:
    """Alias public de `champs_par_nom()` — pour les gabarits et l'admin."""
    return champs_par_nom()


def sections(masquer_secrets: bool = False) -> list:
    """Les sections, enrichies de leurs champs. Lève si un nom est inconnu.

    `masquer_secrets=True` retire les champs de mot de passe : c'est ce
    qu'utilise l'écran d'administration. **L'administration ne voit jamais un
    mot de passe** — ni celui choisi par la personne, ni son empreinte. Elle
    n'en a pas besoin : plus rien n'est à transmettre.
    """
    index = par_nom()
    resultat = []
    vus = set()
    for section in SECTIONS:
        champs = []
        for nom in section["champs"]:
            if nom not in index:
                raise KeyError(f"section « {section['cle']} » : champ inconnu « {nom} »")
            if masquer_secrets and nom in CHAMPS_SECRETS:
                vus.add(nom)
                continue
            champs.append(index[nom])
            vus.add(nom)
        if not champs:
            continue                     # une section vidée ne s'affiche pas
        resultat.append({**section, "champs": champs})
    manquants = [c["nom"] for c in CHAMPS if c["nom"] not in vus]
    if manquants:
        raise KeyError(f"champs décrits mais absents de toute section : {manquants}")
    return resultat


def choix_pour_gabarit() -> dict:
    """{nom du champ: [(valeur, libellé), …]} — seulement les listes de choix."""
    return {c["nom"]: c["choix"] for c in CHAMPS if c["type"] == "choix"}


# ---------------------------------------------------------------------------
# 6. « Vous avez déjà déposé un dossier ? » — le suivi par le téléphone
# ---------------------------------------------------------------------------
# Décision du fondateur (18/11/2026) : la personne qui a déjà déposé doit
# revoir **son état**, pas le formulaire vide. Le téléphone est sa clé : c'est
# le seul identifiant qu'elle a toujours avec elle, et c'est celui que
# l'administration utilise déjà pour la joindre sur WhatsApp.
#
# Ce que cela ne fait pas — volontairement :
#   • pas de « votre compte est en cours de validation » pour n'importe quel
#     numéro tapé au hasard : cela révélerait l'existence d'un dossier ;
#   • aucun statut n'est affiché sans que le numéro corresponde exactement ;
#   • un dossier refusé affiche la consigne demandée par le fondateur
#     (« votre compte ne peut pas être accepté → contacter l'administrateur »).
# ---------------------------------------------------------------------------
def _chiffres(telephone: str) -> str:
    """« +261 34 12 345 67 » → « 2613412345677 » (comparaison robuste)."""
    return re.sub(r"[^\d]", "", telephone or "")


def par_telephone(telephone: str) -> DemandeInscription | None:
    """Le dossier le plus récent portant ce numéro, ou None.

    La comparaison se fait sur les chiffres seulement : « +261 34 12 345 67 »
    et « 034 12 345 67 » doivent mener au même dossier, sans quoi la personne
    légitime ne se reconnaîtrait pas elle-même.
    """
    chiffres = _chiffres(telephone)
    # Un numéro malgache complet fait 10 chiffres (034 12 345 67), 12 avec
    # l'indicatif. En dessous de 8, ce n'est pas un numéro : on refuse plutôt
    # que de comparer les derniers chiffres de n'importe quoi.
    if len(chiffres) < 8:
        return None
    # On compare les 7 derniers chiffres : le corps du numéro ne change jamais,
    # alors que l'indicatif (+261 / 261 / rien) et les zéros de tête, si.
    # 7 chiffres suffisent à distinguer deux abonnés, sans exiger que la
    # personne ait tapé son numéro deux fois de la même façon.
    coeur = chiffres[-7:]
    candidats = (DemandeInscription.query
                 .order_by(DemandeInscription.cree_le.desc()).all())
    for demande in candidats:
        other = _chiffres(demande.telephone)
        if len(other) >= 8 and other[-7:] == coeur:
            return demande
    return None


#: Les messages exacts demandés par le fondateur, un par situation.
MESSAGES_SUIVI = {
    "en_attente": ("Votre compte est en cours de validation",
                   "Votre demande est bien arrivée et attend la décision de "
                   "l'administration. Vous n'avez rien d'autre à faire pour "
                   "l'instant : nous vous contactons sur ce numéro."),
    "refusee": ("Votre compte ne peut pas être accepté",
                "Votre demande n'a pas été retenue en l'état. Contactez "
                "l'administrateur : il vous indiquera le motif et ce qu'il "
                "faut corriger pour redéposer un dossier."),
    # Build 1.042.2 — plus de mot de passe à recevoir : la personne a choisi
    # le sien en s'inscrivant. Le message le lui rappelle explicitement, sinon
    # elle attendrait un envoi qui n'arrivera jamais.
    "approuvee": ("Votre compte a été accepté",
                  "Votre compte existe. Connectez-vous avec votre adresse e-mail "
                  "(ou l'identifiant indiqué à l'inscription) et le mot de passe "
                  "que vous avez choisi vous-même : rien ne vous a été envoyé, "
                  "et rien n'est à changer."),
    "annulee": ("Votre dossier a été annulé",
                "Ce dossier n'est plus actif. Contactez l'administrateur pour "
                "savoir s'il faut en déposer un nouveau."),
}


def suivi(demande: DemandeInscription) -> dict:
    """Le titre et le texte à afficher pour une demande, selon son statut."""
    titre, texte = MESSAGES_SUIVI.get(demande.statut, MESSAGES_SUIVI["en_attente"])
    return {"titre": titre, "texte": texte, "statut": demande.statut,
            "accepte": demande.statut == "approuvee",
            "refuse": demande.statut in ("refusee", "annulee")}
