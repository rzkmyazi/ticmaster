# -*- coding: utf-8 -*-
"""Module « Aller en Allemagne » 🇩🇪 — build 1.038.0.

Un parcours d'accompagnement pour préparer un départ en Allemagne (Au Pair) et
apprendre l'allemand. Le contenu pédagogique vit dans `app/deutsch.py` ; ce
fichier ne contient que la logique : routes, déverrouillage, progression,
XP et favoris.

Règles de progression (calculées, jamais choisies à la main) :

* **A1** est toujours ouvert.
* Un niveau s'ouvre quand le niveau précédent est terminé à **50 %**.
* Le parcours **Au Pair** s'ouvre, lui, dès **50 % de A1** : c'est le cœur de
  l'offre, il ne doit pas attendre la fin de B1.
* Dans un niveau, une leçon s'ouvre quand la précédente est terminée.

Tout est enregistré en base : la progression survit à la déconnexion.
"""
from __future__ import annotations

from datetime import date, timedelta

from flask import (Blueprint, Response, g, jsonify, redirect, render_template, request,
                   url_for)

from .. import allemagne_assistante as assistante
from .. import allemagne_cap as cap
from .. import allemagne_demarches as demarches
from .. import deutsch as cours
from ..deutsch_acces import (acces_de, est_etudiant_deutsch, peut_ouvrir_lecon)
from ..extensions import db
from ..models import (AupairQuestion, DeutschFavori, DeutschLecon, DeutschMot,
                      DeutschProfil, User, utcnow)
from ..security.core import limite_debit, login_required

bp = Blueprint("allemagne", __name__, url_prefix="/allemagne")

#: XP gagnés pour une leçon terminée (le score ajoute jusqu'à 10 de plus).
XP_LECON = 20
#: Seuil d'ouverture d'un niveau : part du niveau précédent à terminer.
SEUIL_NIVEAU = 0.5


# ---------------------------------------------------------------------------
# Lecture de la progression
# ---------------------------------------------------------------------------
def _jour_utc() -> str:
    return utcnow().date().isoformat()


def _maj_serie(fiche: DeutschProfil) -> None:
    """Met à jour la série de jours consécutifs d'apprentissage.

    Un seul passage par jour compte ; un jour manqué remet la série à 1.
    Rien n'est jamais perdu côté données : seule la série courante repart.
    """
    jour = _jour_utc()
    if fiche.dernier_jour == jour:
        return
    hier = (utcnow().date() - timedelta(days=1)).isoformat()
    if fiche.dernier_jour == hier:
        fiche.serie_jours = (fiche.serie_jours or 0) + 1
    else:
        fiche.serie_jours = 1
    fiche.meilleure_serie = max(fiche.meilleure_serie or 0, fiche.serie_jours)
    fiche.dernier_jour = jour


def _seuil_du_niveau(meta: dict, total: int) -> float:
    """Part du niveau à terminer pour ouvrir le niveau suivant.

    Build 1.041.2 — le programme officiel a fait passer l'A1 de 20 à 51
    leçons. Le champ « socle » garde la référence historique : un élève qui
    avait déjà fait la moitié du programme d'hier (10 leçons sur 20) garde son
    accès à l'A2. Les 31 leçons ajoutées sont un approfondissement, pas une
    condition supplémentaire pour avancer dans le parcours.
    """
    if total <= 0:
        return 1.0
    socle = meta.get("socle") or total
    return min(1.0, SEUIL_NIVEAU * socle / total)


def _etat(user_id: int) -> dict:
    """Photo complète de la progression : une seule requête par table.

    Build 1.040.0 — un étudiant Deutsch ne voit **que** les niveaux que la
    Super Admin lui a ouverts : les autres sortent de la photo, donc des
    pages, des exercices et des liens. Les autres comptes gardent tout.
    """
    utilisateur = db.session.get(User, user_id)
    acces = acces_de(utilisateur)
    fiche = DeutschProfil.de(user_id)
    terminees = {l.lecon: l.score for l in DeutschLecon.query.filter_by(user_id=user_id).all()}
    favoris = {f.phrase for f in DeutschFavori.query.filter_by(user_id=user_id).all()}
    mots = DeutschMot.query.filter_by(user_id=user_id).count()

    niveaux = []
    premier_autorise = None             # premier niveau réellement ouvert au compte
    precedent_complet = None            # None = premier niveau (toujours ouvert)
    seuil_precedent = SEUIL_NIVEAU       # seuil du niveau précédent (cf. socle)
    seuil_premier = SEUIL_NIVEAU         # seuil du premier niveau suivi (idem)
    for meta in cours.NIVEAUX:
        lecons = cours.lecons_du_niveau(meta["cle"])
        faites = [l for l in lecons if l["cle"] in terminees]
        part = (len(faites) / len(lecons)) if lecons else 0.0
        autorise = acces.complet or meta["cle"] in acces.niveaux
        if not autorise:
            # Niveau fermé : il ne descend pas dans les pages de l'élève, et il
            # ne bloque pas la progression de son propre parcours (un étudiant
            # A2 n'a pas à terminer un A1 qu'il ne suit pas).
            continue
        if meta["cle"] == "AUP":
            # Parcours bonus : s'ouvre avec la moitié du premier niveau suivi
            # (seuil calculé avec le même socle que ce niveau).
            base = _part_niveau(premier_autorise, terminees) if premier_autorise else 0.0
            ouvert = base >= seuil_premier
        elif precedent_complet is None:
            # Premier niveau du parcours autorisé : toujours ouvert.
            ouvert = True
        else:
            ouvert = precedent_complet >= seuil_precedent

        # Build 1.040.0 — un niveau accordé en plus par la Super Admin est une
        # exception, pas une étape : il s'ouvre tout de suite, sans attendre la
        # moitié du niveau précédent.
        if not acces.complet and meta["cle"] != acces.principal:
            ouvert = True

        # Déverrouillage des leçons à l'intérieur du niveau
        liste = []
        precedente_faite = True
        for lecon in lecons:
            faite = lecon["cle"] in terminees
            # Un chapitre offert nommément par la Super Admin s'ouvre même si
            # le reste du niveau est fermé (autorisation « leçon »).
            offerte = acces.lecon_ouverte(lecon["cle"])
            dispo = (ouvert and (precedente_faite or faite)) or offerte
            liste.append({
                "lecon": lecon,
                "faite": faite,
                "score": terminees.get(lecon["cle"], 0),
                "disponible": dispo,
            })
            precedente_faite = faite
        prochaine = next((x for x in liste if x["disponible"] and not x["faite"]), None)
        niveaux.append({
            "meta": meta,
            "lecons": liste,
            "total": len(lecons),
            "faites": len(faites),
            "part": round(part * 100),
            "ouvert": ouvert,
            "prochaine": prochaine,
        })
        if premier_autorise is None and meta["cle"] != "AUP":
            premier_autorise = meta["cle"]
            seuil_premier = _seuil_du_niveau(meta, len(lecons))
        precedent_complet = part
        seuil_precedent = _seuil_du_niveau(meta, len(lecons))

    lecons_visibles = [lecon for niveau in niveaux for lecon in niveau["lecons"]]
    total = len(lecons_visibles) if not acces.complet else cours.total_lecons()
    done = len([x for x in lecons_visibles if x["faite"]])
    # Niveau courant = le premier niveau ouvert qui n'est pas encore terminé
    # (le parcours Au Pair est un bonus : il ne prend jamais la main).
    courant = niveaux[0]["meta"]["cle"] if niveaux else "A1"
    for niveau in niveaux:
        if niveau["meta"]["cle"] == "AUP" or not niveau["ouvert"]:
            continue
        courant = niveau["meta"]["cle"]
        if niveau["part"] < 100:
            break

    return {
        "fiche": fiche,
        "terminees": terminees,
        "favoris": favoris,
        "mots": mots,
        "niveaux": niveaux,
        "total": total,
        "faites": done,
        "part_globale": round((done / total) * 100) if total else 0,
        "niveau_courant": courant,
        "badges": _badges(terminees, mots, fiche),
    }


def _part_niveau(niveau: str, terminees: dict) -> float:
    lecons = cours.lecons_du_niveau(niveau)
    if not lecons:
        return 0.0
    return len([l for l in lecons if l["cle"] in terminees]) / len(lecons)


def _badges(terminees: dict, mots: int, fiche: DeutschProfil) -> list[dict]:
    """Badges réellement obtenus, avec leur état (aucune décoration vide)."""
    a1 = _part_niveau("A1", terminees)
    a2 = _part_niveau("A2", terminees)
    b1 = _part_niveau("B1", terminees)
    b2 = _part_niveau("B2", terminees)
    aup = _part_niveau("AUP", terminees)

    def niveau(cle, part):
        return all(l["cle"] in terminees for l in cours.lecons_du_niveau(cle))

    catalogue = [
        ("premier-pas", "Erster Schritt", "Terminer sa première leçon", len(terminees) >= 1, "🚀"),
        ("cinq", "Fleißig", "Terminer 5 leçons", len(terminees) >= 5, "📚"),
        ("a1", "A1 geschafft", "Terminer tout le niveau A1", niveau("A1", a1), "🥇"),
        ("a2", "A2 geschafft", "Terminer tout le niveau A2", niveau("A2", a2), "🥈"),
        ("b1", "B1 geschafft", "Terminer tout le niveau B1", niveau("B1", b1), "🥉"),
        ("b2", "B2 geschafft", "Terminer tout le niveau B2", niveau("B2", b2), "🏅"),
        ("aup", "Au-pair bereit", "Terminer le parcours Au Pair", niveau("AUP", aup), "❤️"),
        ("mots50", "Wortschatz", "Apprendre 50 mots", mots >= 50, "🧠"),
        ("serie7", "Sieben Tage", "7 jours d'affilée", (fiche.serie_jours or 0) >= 7, "🔥"),
        ("xp500", "XP-Sammler", "Atteindre 500 XP", (fiche.xp or 0) >= 500, "⭐"),
    ]
    return [{"cle": c, "nom": n, "condition": d, "obtenu": bool(ok), "emoji": e}
            for c, n, d, ok, e in catalogue]


def resume_rapide(user_id: int) -> dict:
    """Résumé affiché sur la carte « Mon espace » — lecture seule.

    Volontairement sans écriture : ouvrir son tableau de bord ne doit pas
    créer de ligne en base. La fiche n'est créée qu'au premier vrai progrès.
    """
    faits = {l.lecon for l in DeutschLecon.query.filter_by(user_id=user_id).all()}
    fiche = DeutschProfil.query.filter_by(user_id=user_id).first()
    total = cours.total_lecons()
    return {
        "commence": bool(faits),
        "faites": len(faits),
        "total": total,
        "part": round(len(faits) * 100 / total) if total else 0,
        "xp": fiche.xp if fiche else 0,
        "serie": fiche.serie_jours if fiche else 0,
        "aupair": len(cours.lecons_du_niveau("AUP")),
    }


@bp.app_context_processor
def _donnees_assistante():
    """Le widget vit sur toutes les pages de l'espace : il lui faut son accueil.

    On ne calcule qu'une chaîne courte — aucun accès à la base, aucun coût.
    """
    return {"accueil_assistante": assistante.salutation()}


@bp.app_context_processor
def _acces_a2():
    """`acces_a2` pour tous les gabarits : l'onglet « Cours A2.1 » de la
    navigation (`_onglets.html`) n'existe que pour les comptes autorisés
    (niveau A2 ou administrateur).

    Même calcul que la carte A2.1 de `mes_cours`, mais servi ici aux pages qui
    ne passent pas la valeur explicitement. Zéro requête pour un anonyme ou un
    non-Deutsch, une seule pour un Deutsch qui n'est pas à A2.
    """
    from ..a2_acces import autorise_niveau
    return {"acces_a2": autorise_niveau(getattr(g, "user", None))}


@bp.app_context_processor
def _niveaux_visibles():
    """Les niveaux scolaires que ce compte a le droit de voir (build 1.064.0).

    Chaque élève ne voit que **son** niveau : la carte « Parcours A1 » de
    `cours.html` et l'onglet « Programme B1 » de `_onglets.html` se ferment
    aux autres — A1, A2, B1 et B2 ne se voient pas entre eux (les entrées
    seulement : les pages restent ouvertes à l'URL, décision du fondateur).

    Même mécanisme que `_etat` : `acces_de` lit le niveau principal **et** les
    autorisations exceptionnelles, donc une exception « niveau » accordée par
    la Super Admin rouvre l'entrée. L'Au Pair n'est pas un niveau scolaire :
    il reste visible pour tous.
    """
    acces = acces_de(getattr(g, "user", None))
    return {"niveaux_visibles": {meta["cle"] for meta in cours.NIVEAUX
                                 if meta["cle"] != "AUP"
                                 and acces.niveau_ouvert(meta["cle"])}}


def _maj_affichee() -> str:
    """La date de vérification des démarches, au format français."""
    return date.fromisoformat(demarches.MISE_A_JOUR).strftime("%d/%m/%Y")


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------
@bp.route("/espace")
@login_required
def espace():
    """Espace d'apprentissage personnalisé — « Willkommen! 🇩🇪 ».

    C'est l'accueil des étudiants Deutsch : leur niveau, leurs leçons
    autorisées, leur progression réelle, leurs exercices, leurs résultats,
    leurs récompenses et leur Battle allemande. Les autres comptes y accèdent
    aussi : ils y voient simplement tout le parcours.
    """
    etat = _etat(g.user.id)
    acces = acces_de(g.user)
    niveaux_ouverts = [n for n in etat["niveaux"] if n["ouvert"]]
    prochaine = next((n["prochaine"] for n in niveaux_ouverts if n["prochaine"]), None)
    return render_template(
        "allemagne/espace.html", etat=etat, acces=acces, prochaine=prochaine,
        deutsch=est_etudiant_deutsch(g.user), onglet="espace",
    )


@bp.route("/")
@login_required
def accueil():
    """Page d'accueil « Aller en Allemagne » : les possibilités, puis Au Pair.

    Build 1.042.4 : si la personne a enregistré sa date de départ, un bandeau
    « cap départ » l'attend ici — elle n'a plus à retourner dans les démarches
    pour savoir combien de temps il lui reste.
    """
    etat = _etat(g.user.id)
    depart = cap.depart_du_cap(g.user)
    bandeau = None
    if depart is not None:
        semaines = cap.semaines_avant(depart)
        if semaines is not None:
            phases = demarches.retroplanning(semaines)
            bandeau = {
                "depart": depart, "semaines": semaines,
                "retards": [p for p in phases if p["etat"] == "retard"],
                "part": etat.get("part_globale") or 0,
            }
    return render_template("allemagne/accueil.html", etat=etat, niveaux=cours.NIVEAUX,
                           chiffres=demarches.CHIFFRES[:6],
                           nb_pieces=len(demarches.PIECES),
                           cap_bandeau=bandeau,
                           maj_affichee=_maj_affichee())


@bp.route("/deutsch")
@login_required
def dashboard():
    """Tableau de bord d'apprentissage (niveaux, progression, prochaine leçon)."""
    etat = _etat(g.user.id)
    return render_template("allemagne/dashboard.html", etat=etat, niveaux=cours.NIVEAUX,
                           onglet="accueil")


@bp.route("/cours")
@login_required
def mes_cours():
    etat = _etat(g.user.id)
    # Build 1.062.0 — la carte A2.1 n'apparaît que pour les comptes autorisés
    # (niveau A2 ou administrateur). La garde est côté serveur : la carte est
    # un raccourci, pas une porte.
    from ..a2_acces import autorise_niveau as acces_a2
    return render_template("allemagne/cours.html", etat=etat, niveaux=cours.NIVEAUX,
                           onglet="cours", acces_a2=acces_a2(g.user))


@bp.route("/aupair")
@login_required
def aupair():
    """Les 9 modules du parcours Au Pair.

    Build 1.041.9 — **erreur 500 corrigée**. Cette page faisait
    `next(n for n in etat["niveaux"] if n["meta"]["cle"] == "AUP")` sans valeur
    de repli. Or `_etat()` retire les niveaux qu'un étudiant Deutsch n'a pas le
    droit de suivre : pour un compte A1, A2, B1 ou B2, le parcours « AUP »
    n'était pas dans la liste (il n'est pas un niveau scolaire accordé au
    compte). `next()` levait donc `StopIteration` → **500 pour tous les
    étudiants Deutsch**, quel que soit leur niveau. Un élève normal et un
    administrateur voyaient la page correctement, ce qui masquait le défaut.

    Le parcours Au Pair est un **bonus du parcours allemand** : il s'affiche
    pour tous les étudiants Deutsch. Quand il n'est pas dans l'état, on le
    reconstruit ici, verrouillé, avec son vrai contenu (aucune fiche inventée).
    """
    etat = _etat(g.user.id)
    niveau = _niveau_aupair(etat, g.user)
    lecons = niveau["lecons"]
    return render_template("allemagne/aupair.html", etat=etat, lecons=lecons,
                           niveau=niveau, onglet="aupair",
                           maj_affichee=_maj_affichee())


def _niveau_aupair(etat: dict, user) -> dict:
    """Le bloc « AUP » de la page Parcours Au Pair, toujours présent.

    S'il figure dans l'état (compte complet, ou niveau accordé), on le renvoie
    tel quel : c'est lui qui porte le déverrouillage réel des leçons. Sinon, on
    fabrique le même dictionnaire à partir de `cours.lecons_du_niveau("AUP")`,
    verrouillé — un étudiant A1 voit donc le parcours, avec ses 9 modules et
    leur nom, mais sans pouvoir l'ouvrir avant la moitié de son niveau.
    """
    for bloc in etat["niveaux"]:
        if bloc["meta"]["cle"] == "AUP":
            return bloc

    from .. import deutsch as cours

    meta = next(m for m in cours.NIVEAUX if m["cle"] == "AUP")
    terminees = {l.lecon for l in DeutschLecon.query.filter_by(user_id=user.id).all()}
    lecons = [
        {"lecon": lecon,
         "faite": lecon["cle"] in terminees,
         "score": 0,
         "disponible": False}
        for lecon in cours.lecons_du_niveau("AUP")
    ]
    return {"meta": meta, "lecons": lecons, "total": len(lecons), "faites": 0,
            "part": 0, "ouvert": False, "prochaine": None}


@bp.route("/demarches", methods=["GET", "POST"])
@login_required
def demarches_page():
    """Visa et démarches : le dossier réel, daté et sourcé.

    Build 1.042.4 — trois changements demandés par le fondateur (« faire toutes
    les modifications » de la zone route vers l'Allemagne) :

    1. le **calendrier passe en tête** : il était à 5 110 px, six écrans plus
       bas, alors que le bouton d'en-tête promettait de le calculer ;
    2. la **date de départ est mémorisée** (préférences du compte) : plus besoin
       de la re-taper à chaque visite, et le même cap se retrouve ailleurs ;
    3. un bloc **« Mon cap départ »** résume la route en un écran : compte à
       rebours, allemand réellement fait, retard éventuel, prochaine action.

    Le POST enregistre ; le GET affiche. Aucune donnée n'est inventée : tout
    vient de `allemagne_cap` et de `allemagne_demarches`.
    """
    from ..models import DemandeInscription
    from ..deutsch_acces import acces_de as _acces  # noqa: F401  (garde le socle)

    if request.method == "POST":
        depart_txt = (request.form.get("depart") or "").strip()
        rdv_txt = (request.form.get("rdv") or "").strip()
        rdv = None
        if rdv_txt:
            try:
                rdv = max(0.0, float(rdv_txt))
            except ValueError:
                rdv = None
        if depart_txt:
            try:
                saisie = date.fromisoformat(depart_txt)
            except ValueError:
                from flask import flash
                flash("Cette date de départ n'est pas lisible : rien n'a été enregistré.", "warn")
                return redirect(url_for("allemagne.demarches_page"))
            if saisie <= date.today():
                from flask import flash
                flash("Cette date est déjà passée : choisis un départ à venir. "
                      "Rien n'a été enregistré.", "warn")
                return redirect(url_for("allemagne.demarches_page"))
        cap.ecrire_cap(g.user, depart_txt or None, rdv)
        db.session.commit()
        from flask import flash
        if depart_txt:
            flash("Cap enregistré : ton compte à rebours te suivra dans tout l'espace.", "success")
        else:
            flash("Date effacée : le calendrier reprend le scénario d'un an.", "success")
        return redirect(url_for("allemagne.demarches_page"))

    etat = _etat(g.user.id)
    aujourd_hui = date.today()
    depart_enregistre = cap.depart_du_cap(g.user)
    rdv_enregistre = cap.rdv_du_cap(g.user)

    # Rétro-compatibilité : `?depart=` et `?rdv=` restent acceptés (liens
    # existants, tests, partage d'URL) ; l'enregistrement passe par le POST.
    depart = depart_enregistre or aujourd_hui + timedelta(weeks=52)
    depart_txt = request.args.get("depart", "").strip()
    if depart_txt:
        try:
            depart = date.fromisoformat(depart_txt)
        except ValueError:
            pass
    reste_rdv = rdv_enregistre
    brut_rdv = request.args.get("rdv", "").strip()
    if brut_rdv:
        try:
            reste_rdv = float(brut_rdv)
        except ValueError:
            pass
    if depart <= aujourd_hui:
        depart = aujourd_hui + timedelta(weeks=52)

    semaines = max(0, (depart - aujourd_hui).days // 7)
    etapes = demarches.retroplanning(semaines)
    total = demarches.delai_total(reste_rdv)
    message = demarches.message_calendrier(semaines, etapes, total)

    # --- l'allemand réel, pour le verdict de rythme -----------------------
    allemand = _rythme_allemand(g.user.id, etat, semaines)

    # --- le dossier d'inscription, s'il existe ---------------------------
    statut_demande, reference = "", ""
    try:
        demande = (DemandeInscription.query
                   .filter_by(email=(g.user.email or "").lower())
                   .order_by(DemandeInscription.cree_le.desc()).first())
        if demande is not None:
            statut_demande, reference = demande.statut, demande.reference
    except Exception:                       # base ancienne : on n'affiche rien
        pass

    vue_cap = cap.cap_depart(depart, aujourd_hui, reste_rdv, allemand, statut_demande)
    vue_cap["enregistre"] = depart_enregistre is not None

    return render_template(
        "allemagne/demarches.html", etat=etat, onglet="demarches",
        maj=demarches.MISE_A_JOUR,
        maj_affichee=_maj_affichee(),
        chiffres=demarches.CHIFFRES, demarches=demarches.DEMARCHES,
        pieces=demarches.PIECES, plan=demarches.PLAN, questions=demarches.QUESTIONS,
        lettre_de=demarches.LETTRE_DE, lettre_fr=demarches.LETTRE_FR,
        sources=demarches.SOURCES, etapes_calendrier=etapes,
        calendrier_message=message,
        depart_defaut=depart.isoformat(), aujourd_hui_txt=aujourd_hui.isoformat(),
        total=total, cap=vue_cap, scenarios=cap.scenarios_dates(aujourd_hui),
        rdv_enregistre=(reste_rdv if reste_rdv is not None else ""),
        statut_demande=statut_demande, reference_demande=reference,
    )


def _rythme_allemand(user_id: int, etat: dict, semaines: float) -> dict:
    """Le rythme de leçons mesuré sur les dates réelles de fin de leçon.

    Aucune invention : si la table est vide ou trop récente, `verdict` vaut
    « inconnu » et le gabarit le dit au lieu de juger.
    """
    from ..models import DeutschLecon

    try:
        lignes = (DeutschLecon.query.filter_by(user_id=user_id)
                  .with_entities(DeutschLecon.termine_le).all())
        dates = [l[0].date() for l in lignes if l[0] is not None]
    except Exception:                       # pragma: no cover — base ancienne
        dates = []
    faites = int(etat.get("faites") or 0)
    total_lecons = int(etat.get("total") or 0)
    return cap.rythme_allemand(dates, faites, total_lecons, semaines)


@bp.route("/assistante")
@login_required
def assistante_page():
    """Mme Aupair — l'assistante virtuelle de l'espace.

    Elle répond avec une base de fiches vérifiées et datées. La question est
    enregistrée (sans donnée personnelle) : les questions sans réponse
    servent à compléter la base, pas à surveiller l'élève.
    """
    etat = _etat(g.user.id)
    return render_template(
        "allemagne/assistante.html", etat=etat, onglet="assistante",
        accueil=assistante.salutation(),
        maj_assistante=date.fromisoformat(assistante.savoirs.MISE_A_JOUR).strftime("%d/%m/%Y"),
        suggestions=assistante.savoirs.SUGGESTIONS,
        toutes_les_questions=assistante.toutes_les_questions()[:18],
        nb_fiches=len(assistante.TOUTES),
        nb_questions=len(assistante.toutes_les_questions()),
        sources=assistante.savoirs.SOURCES,
        maj_affichee=_maj_affichee(),
    )


@bp.route("/lecon/<cle>")
@login_required
def lecon(cle):
    """Une leçon, son quiz, et sa validation enregistrée en base."""
    contenu = cours.par_cle(cle)
    if contenu is None:
        return redirect(url_for("allemagne.dashboard"))
    # Build 1.040.0 — l'autorisation de niveau est vérifiée AVANT la
    # progression : un étudiant A1 qui tape l'URL d'une leçon B2 reçoit la
    # page « 🔒 Dieser Kurs ist gesperrt ! », jamais le contenu.
    if not peut_ouvrir_lecon(g.user, cle):
        return render_template("allemagne/bloquee.html", contenu=contenu,
                               niveau=contenu["niveau"], onglet="cours"), 403
    etat = _etat(g.user.id)
    # Une leçon verrouillée n'est pas accessible par URL directe : le
    # déverrouillage est une règle serveur, pas un simple grisé dans la page.
    dispo = next((x for n in etat["niveaux"] for x in n["lecons"]
                  if x["lecon"]["cle"] == cle), None)
    if dispo is None or not dispo["disponible"]:
        return render_template("allemagne/verrouillee.html", etat=etat,
                               contenu=contenu, onglet="cours"), 403
    index = cours.index_lecon(cle)
    suivante = cours.lecons_ordonnees()[index + 1] if index + 1 < cours.total_lecons() else None
    return render_template("allemagne/lecon.html", contenu=contenu, etat=etat,
                           dispo=dispo, suivante=suivante, onglet="cours")


@bp.route("/phrases")
@login_required
def phrases():
    # Les phrases sont un vocabulaire transversal (elles ne dépendent pas d'un
    # niveau) : elles restent ouvertes à tous les comptes.
    etat = _etat(g.user.id)
    return render_template("allemagne/phrases.html", etat=etat, phrases=cours.PHRASES,
                           onglet="phrases")


@bp.route("/vocabulaire")
@login_required
def vocabulaire():
    """Toutes les paires allemand → français, pour les flashcards."""
    etat = _etat(g.user.id)
    paires, vus = [], set()
    for lecon in cours.lecons_ordonnees():
        if not peut_ouvrir_lecon(g.user, lecon["cle"]):
            continue
        for allemand, francais, pron in lecon["vocabulaire"]:
            if allemand in vus:
                continue
            vus.add(allemand)
            paires.append({"de": allemand, "fr": francais, "pron": pron, "lecon": lecon["cle"]})
    return render_template("allemagne/vocabulaire.html", etat=etat, paires=paires,
                           onglet="vocabulaire")


@bp.route("/ecoute")
@login_required
def ecoute():
    """Compréhension orale : des dialogues réels du parcours, à écouter."""
    etat = _etat(g.user.id)
    dialogues = [l for l in cours.lecons_ordonnees()
                 if l["niveau"] in ("A1", "A2", "AUP") and peut_ouvrir_lecon(g.user, l["cle"])][:9]
    return render_template("allemagne/ecoute.html", etat=etat, dialogues=dialogues,
                           onglet="ecoute")


@bp.route("/exercices")
@login_required
def exercices():
    etat = _etat(g.user.id)
    banque = []
    for lecon in cours.lecons_ordonnees():
        if not peut_ouvrir_lecon(g.user, lecon["cle"]):
            continue
        for i, ex in enumerate(lecon["exercices"]):
            banque.append({"id": f"{lecon['cle']}:{i}", "exercice": ex,
                           "lecon": lecon["titre"], "niveau": lecon["niveau"]})
    return render_template("allemagne/exercices.html", etat=etat, banque=banque,
                           onglet="exercices")


@bp.route("/evaluations")
@login_required
def evaluations():
    """Évaluations autorisées : le relevé des quiz de leçon, corrigés serveur.

    Aucune note n'est inventée : chaque ligne vient de `deutsch_lecons` (le
    meilleur score obtenu) et seuls les niveaux autorisés apparaissent. Un
    étudiant A1 ne voit donc jamais une évaluation A2/B1/B2 — même en tapant
    l'URL, puisque la liste est construite à partir de l'état filtré.
    """
    etat = _etat(g.user.id)
    acces = acces_de(g.user)
    niveaux = []
    total_faites = total_note = 0
    for niveau in etat["niveaux"]:
        if niveau["meta"]["cle"] == "AUP":
            continue
        lignes = []
        for item in niveau["lecons"]:
            lecon = item["lecon"]
            if not peut_ouvrir_lecon(g.user, lecon["cle"]):
                continue
            lignes.append({
                "cle": lecon["cle"],
                "titre": lecon["titre"],
                "score": item["score"],
                "faite": item["faite"],
                "disponible": item["disponible"],
                "questions": len(lecon.get("exercices") or []),
            })
            if item["faite"]:
                total_faites += 1
                total_note += item["score"]
        if lignes:
            faites = [l for l in lignes if l["faite"]]
            niveaux.append({
                "meta": niveau["meta"],
                "lignes": lignes,
                "faites": len(faites),
                "moyenne": round(sum(l["score"] for l in faites) / len(faites)) if faites else 0,
            })
    return render_template(
        "allemagne/evaluations.html", etat=etat, acces=acces, niveaux=niveaux,
        total_faites=total_faites,
        moyenne=round(total_note / total_faites) if total_faites else 0,
        onglet="evaluations",
    )


@bp.route("/manifest.webmanifest")
def manifeste():
    """Manifeste PWA de l'espace allemand (build 1.041.0).

    Les étudiants Deutsch n'appartiennent pas à « TIC MASTER Aupairworld MADA » :
    lorsqu'ils installent leur espace, l'application s'appelle
    « Deutsch by Aupairworld MADA » et s'ouvre directement sur leur espace.
    Le manifeste du site reste inchangé pour tous les autres comptes.
    """
    data = {
        "name": "Deutsch by Aupairworld MADA",
        "short_name": "Deutsch",
        "description": "Apprendre l'allemand du niveau A1 au B2 : leçons, vocabulaire, "
                       "écoute, exercices et Battle Allemagne.",
        "start_url": url_for("allemagne.espace"),
        "scope": "/allemagne/",
        "display": "standalone",
        "orientation": "portrait-primary",
        "background_color": "#fff7ec",
        "theme_color": "#1f1a16",
        "lang": "fr",
        "dir": "ltr",
        "categories": ["education"],
        "icons": [
            {"src": url_for("static", filename="img/icon-192.png"),
             "sizes": "192x192", "type": "image/png", "purpose": "any maskable"},
            {"src": url_for("static", filename="img/icon-512.png"),
             "sizes": "512x512", "type": "image/png", "purpose": "any maskable"},
        ],
    }
    return Response(jsonify(data).get_data(), mimetype="application/manifest+json")


@bp.route("/progression")
@login_required
def progression():
    etat = _etat(g.user.id)
    return render_template("allemagne/progression.html", etat=etat, onglet="progression")


@bp.route("/parametres", methods=["GET", "POST"])
@login_required
def parametres():
    """Réglages : voix, vitesse de lecture, couleur d'accent des flashcards."""
    fiche = DeutschProfil.de(g.user.id)
    if request.method == "POST":
        from flask import flash
        voix = (request.form.get("voix") or "de-DE").strip()[:10]
        try:
            vitesse = max(0.5, min(1.5, float(request.form.get("vitesse") or 0.9)))
        except ValueError:
            vitesse = 0.9
        # On n'écrase que nos propres clés : les autres réglages du site
        # (thème, bannière…) restent intacts.
        g.user.set_pref("deutsch_voix", voix)
        g.user.set_pref("deutsch_vitesse", vitesse)
        # Masquer le français d'abord : mode auto-évaluation de la bibliothèque.
        g.user.set_pref("deutsch_masquer_fr", bool(request.form.get("masquer_fr")))
        db.session.commit()
        flash("Réglages enregistrés.", "success")
    prefs = g.user.get_prefs()
    etat = _etat(g.user.id)
    return render_template("allemagne/parametres.html", etat=etat, prefs=prefs, onglet="parametres")


# ---------------------------------------------------------------------------
# API — tout passe par le serveur, rien n'est « joué » dans le navigateur
# ---------------------------------------------------------------------------
@bp.route("/api/lecon/<cle>/terminer", methods=["POST"])
@login_required
def api_terminer(cle):
    """Enregistre une leçon terminée et calcule XP, score et série."""
    contenu = cours.par_cle(cle)
    if contenu is None:
        return jsonify({"ok": False, "error": "Leçon inconnue."}), 404
    if not peut_ouvrir_lecon(g.user, cle):
        return jsonify({"ok": False, "error": "Ce niveau ne t'est pas autorisé.",
                        "verrou": True}), 403
    etat = _etat(g.user.id)
    dispo = next((x for n in etat["niveaux"] for x in n["lecons"]
                  if x["lecon"]["cle"] == cle), None)
    if dispo is None or not dispo["disponible"]:
        return jsonify({"ok": False, "error": "Cette leçon est encore verrouillée."}), 403

    charge = request.get_json(silent=True) or request.form
    try:
        score = max(0, min(100, int(charge.get("score") or 0)))
    except (TypeError, ValueError):
        score = 0
    # Un quiz raté peut être rejoué : on garde toujours le MEILLEUR score.
    lignes = charge.get("mots") or []
    if not isinstance(lignes, list):
        lignes = []

    deja = DeutschLecon.query.filter_by(user_id=g.user.id, lecon=cle).first()
    premiere_fois = deja is None
    if premiere_fois:
        deja = DeutschLecon(user_id=g.user.id, lecon=cle, score=score)
        db.session.add(deja)
    else:
        deja.score = max(deja.score or 0, score)
        deja.termine_le = utcnow()

    fiche = DeutschProfil.de(g.user.id)
    gagne = 0
    if premiere_fois:
        gagne = XP_LECON + round(score / 10)
        fiche.xp = (fiche.xp or 0) + gagne
    else:
        # Rejouer une leçon déjà faite n'inflate pas les XP indéfiniment.
        gagne = max(0, round(score / 10) - round((deja.score or 0) / 10))
    _maj_serie(fiche)

    # Mots découverts pendant la leçon (flashcards de la page)
    appris = 0
    for mot in lignes[:60]:
        mot = str(mot).strip()[:120]
        if not mot:
            continue
        existe = DeutschMot.query.filter_by(user_id=g.user.id, mot=mot).first()
        if existe is None:
            db.session.add(DeutschMot(user_id=g.user.id, mot=mot, reussites=1))
            appris += 1
        else:
            existe.reussites = (existe.reussites or 0) + 1
            existe.vu_le = utcnow()
    db.session.commit()

    nouvel_etat = _etat(g.user.id)
    return jsonify({
        "ok": True,
        "score": deja.score,
        "xp": fiche.xp,
        "gagne": gagne,
        "serie": fiche.serie_jours,
        "mots_appris": appris,
        "part_globale": nouvel_etat["part_globale"],
        "faites": nouvel_etat["faites"],
        "badges": [b for b in nouvel_etat["badges"] if b["obtenu"]],
        "suivante": (cours.lecons_ordonnees()[cours.index_lecon(cle) + 1]["cle"]
                     if cours.index_lecon(cle) + 1 < cours.total_lecons() else ""),
    })


@bp.route("/api/mot", methods=["POST"])
@login_required
def api_mot():
    """Flashcards : un mot su, un mot à revoir."""
    charge = request.get_json(silent=True) or request.form
    mot = (charge.get("mot") or "").strip()[:120]
    if not mot:
        return jsonify({"ok": False, "error": "Mot manquant."}), 400
    reussi = bool(charge.get("reussi"))
    ligne = DeutschMot.query.filter_by(user_id=g.user.id, mot=mot).first()
    if ligne is None:
        ligne = DeutschMot(user_id=g.user.id, mot=mot, reussites=1 if reussi else 0)
        db.session.add(ligne)
    elif reussi:
        ligne.reussites = (ligne.reussites or 0) + 1
    ligne.vu_le = utcnow()
    fiche = DeutschProfil.de(g.user.id)
    if reussi:
        fiche.xp = (fiche.xp or 0) + 2
        _maj_serie(fiche)
    db.session.commit()
    return jsonify({"ok": True, "xp": fiche.xp,
                    "mots": DeutschMot.query.filter_by(user_id=g.user.id).count()})


@bp.route("/api/favori", methods=["POST"])
@login_required
def api_favori():
    """Ajoute ou retire une phrase des favoris (bascule, rien n'est supprimé)."""
    charge = request.get_json(silent=True) or request.form
    cle = (charge.get("phrase") or "").strip()[:80]
    if cours.phrase(cle) is None:
        return jsonify({"ok": False, "error": "Phrase inconnue."}), 404
    ligne = DeutschFavori.query.filter_by(user_id=g.user.id, phrase=cle).first()
    if ligne is None:
        db.session.add(DeutschFavori(user_id=g.user.id, phrase=cle))
        actif = True
    else:
        db.session.delete(ligne)      # décocher = retirer des favoris
        actif = False
    db.session.commit()
    total = DeutschFavori.query.filter_by(user_id=g.user.id).count()
    return jsonify({"ok": True, "favori": actif, "total": total})


@bp.route("/api/exercice", methods=["POST"])
@login_required
def api_exercice():
    """Corrige un exercice — la réponse n'est jamais validée par le navigateur."""
    charge = request.get_json(silent=True) or request.form
    identifiant = (charge.get("id") or "").strip()
    if ":" not in identifiant:
        return jsonify({"ok": False, "error": "Exercice inconnu."}), 404
    cle, _, position = identifiant.partition(":")
    contenu = cours.par_cle(cle)
    if contenu is None or not position.isdigit():
        return jsonify({"ok": False, "error": "Exercice inconnu."}), 404
    if not peut_ouvrir_lecon(g.user, cle):
        return jsonify({"ok": False, "error": "Ce niveau ne t'est pas autorisé.",
                        "verrou": True}), 403
    try:
        exercice = contenu["exercices"][int(position)]
    except (IndexError, ValueError):
        return jsonify({"ok": False, "error": "Exercice introuvable."}), 404
    juste = cours.verifier_exercice(exercice, charge.get("reponse"))
    return jsonify({"ok": True, "juste": juste,
                    "explication": exercice.get("explication", ""),
                    "attendu": (exercice["choix"][exercice["bonne"]]
                                if exercice.get("type") == "qcm" else
                                (exercice.get("reponses") or [""])[0])})


@bp.route("/api/calendrier")
@login_required
def api_calendrier():
    """Recalcule le calendrier de départ à la demande (aucune donnée inventée :
    on relit les mêmes durées vérifiées que la page)."""
    depart_txt = (request.args.get("depart") or "").strip()
    try:
        depart = date.fromisoformat(depart_txt)
    except ValueError:
        return jsonify({"ok": False, "error": "Date de départ illisible (AAAA-MM-JJ)."}), 400
    aujourd_hui = date.today()
    if depart <= aujourd_hui:
        return jsonify({"ok": False,
                        "error": "Choisis une date après aujourd'hui."}), 400
    reste_rdv = None
    brut = (request.args.get("rdv") or "").strip()
    if brut:
        try:
            reste_rdv = max(0.0, float(brut))
        except ValueError:
            reste_rdv = None
    semaines = (depart - aujourd_hui).days // 7
    total = demarches.delai_total(reste_rdv)
    return jsonify({
        "ok": True,
        "semaines": semaines,
        "total": total,
        "assez_de_temps": not any(e["etat"] == "retard"
                                 for e in demarches.retroplanning(semaines)),
        "etapes": demarches.retroplanning(semaines),
        "message": demarches.message_calendrier(semaines,
                                                demarches.retroplanning(semaines), total),
        "verifie_le": demarches.MISE_A_JOUR,
    })


@bp.route("/api/assistante", methods=["POST"])
@login_required
@limite_debit("assistante", limite=40, fenetre=300,
              message="Tu as posé beaucoup de questions d'un coup. Réessaie dans quelques minutes.")
def api_assistante():
    """Répond à une question — le moteur est ici, jamais dans le navigateur.

    Aucune réponse n'est inventée : `assistante.repondre()` ne compose qu'avec
    les fiches vérifiées de `app/allemagne_savoirs.py`.
    """
    charge = request.get_json(silent=True) or request.form
    question = (charge.get("question") or "").strip()
    if not question:
        return jsonify({"ok": False, "error": "Écris une question pour commencer."}), 400
    if len(question) > 400:
        return jsonify({"ok": False,
                        "error": "La question est trop longue (400 caractères maximum)."}), 400

    reponse = assistante.repondre(question)
    # On garde la trace pour améliorer les fiches — jamais le texte brut au-delà
    # de la question elle-même, et aucune donnée personnelle.
    try:
        db.session.add(AupairQuestion(
            user_id=getattr(g.user, "id", None),
            question=question[:400],
            fiches=",".join(reponse["fiches"])[:200],
            repondu=bool(reponse["ok"]),
        ))
        db.session.commit()
    except Exception:                       # une trace ne doit jamais casser une réponse
        db.session.rollback()

    return jsonify({
        "ok": True,
        "reponse": reponse["ok"],
        "texte": reponse["texte"],
        "fiches": reponse["fiches"],
        "suggestions": reponse["suggestions"],
        "sources": reponse["sources"],
        "verifie_le": reponse["verifie_le"],
    })


@bp.route("/api/assistante/sans-reponse")
@login_required
def api_assistante_sans_reponse():
    """Les questions restées sans réponse — pour l'équipe, pas pour l'élève."""
    if not (g.user.is_admin or g.user.is_super_admin):
        return jsonify({"ok": False, "error": "Réservé à l'équipe."}), 403
    lignes = (AupairQuestion.query.filter_by(repondu=False)
              .order_by(AupairQuestion.cree_le.desc()).limit(50).all())
    return jsonify({"ok": True, "total": len(lignes),
                    "questions": [{"question": q.question,
                                   "le": q.cree_le.strftime("%d/%m/%Y %H:%M")} for q in lignes]})
