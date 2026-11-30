# -*- coding: utf-8 -*-
"""Pages publiques : accueil, à propos (Aupairworld MADA), santé, PWA."""
from __future__ import annotations

from flask import (
    Blueprint, current_app, g, jsonify, redirect, render_template, request, session, url_for,
    Response, send_from_directory,
)

from ..extensions import db
from ..models import User, ROLE_SUPER_ADMIN, ROLE_ADMIN, STATUS_ACTIVE

bp = Blueprint("public", __name__)


@bp.route("/", methods=["GET", "POST"])
def index():
    """Accueil public : formulaire de connexion intégré en haut de page.

    Le traitement du POST est le même que sur /auth/connexion (fonction
    `attempt_login`), ce qui garantit une politique de sécurité identique :
    limitation par IP, verrouillage du compte, messages d'erreur génériques,
    cookie httpOnly et session serveur révocable.
    """
    # Build 1.035.0 — demandé par le fondateur : « quand j'ouvre le site c'est
    # pas le Dashboard qui s'ouvre en premier, mais l'actualité ». Une personne
    # déjà connectée arrive donc sur le fil d'actualité ; le tableau de bord
    # reste accessible par le menu de son espace.
    if g.get("user"):
        return redirect(url_for("actualites.index"))

    # import local : évite tout cycle d'import entre les blueprints
    from .auth import attempt_login, sign_in_response

    error = None
    identifier = ""
    remember = False

    if request.method == "POST":
        identifier = (request.form.get("identifier") or "").strip()
        remember = (request.form.get("remember") or "").lower() in ("1", "on", "true", "yes", "oui")
        result = attempt_login(identifier, request.form.get("password") or "", remember)

        if result["status"] == "ok":
            return sign_in_response(
                result, remember, request.args.get("next") or request.form.get("next")
            )
        if result["status"] == "limited":
            return render_template("errors/429.html", message=result["message"]), 429
        error = result.get("error")

    # Bannière d'accueil (V3.6 build 1.005.7). `hero.vue()` renvoie None si elle
    # est désactivée ou sans image : la page reste alors strictement identique.
    from .. import hero

    return render_template(
        "public/index.html",
        hero=hero.vue(),
        error=error,
        identifier=identifier,
        remember=remember,
        notice=request.args.get("notice"),
    )


@bp.route("/decouvrir")
def discover():
    """Page dédiée à la découverte de la plateforme.

    Volontairement synthétique : aucune liste détaillée des modules (elle reste
    réservée à l'espace de l'apprenant connecté).
    """
    from .. import hero

    return render_template("public/decouvrir.html", hero=hero.vue())


@bp.route("/a-propos")
def about():
    """Page « à propos » : cible du lien Aupairworld MADA."""
    super_admins = (
        User.query.filter_by(role=ROLE_SUPER_ADMIN, status=STATUS_ACTIVE)
        .order_by(User.created_at.asc())
        .all()
    )
    admins = (
        User.query.filter_by(role=ROLE_ADMIN, status=STATUS_ACTIVE)
        .order_by(User.created_at.asc())
        .all()
    )
    # Build 1.041.3 — le gabarit attend `super_admin` (au singulier) : sans
    # cette clé, la fiche du fondateur ne s'affichait pas du tout. On garde
    # la liste complète pour l'administration, et la première fiche pour la
    # carte mise en avant.
    return render_template("public/about.html",
                           super_admin=super_admins[0] if super_admins else None,
                           super_admins=super_admins, admins=admins)


@bp.route("/sante")
def health():
    """Health check pour Render / sondes de disponibilité."""
    try:
        db.session.execute(db.text("SELECT 1"))
        db_ok = True
    except Exception:  # pragma: no cover
        db_ok = False
    from .. import veille

    info = veille.etat()
    from ..version import infos as infos_version

    payload = {
        "status": "ok" if db_ok else "degraded",
        "database": db_ok,
        "app": "TIC MASTER",
        # Version servie réellement par CE processus (utile après un déploiement).
        "version": infos_version(),
        # Veille 24 h/24 : ce serveur réveille Render toutes les 5 minutes.
        "veille": info["active"],
        "veille_dernier": info["derniers"][0]["at"] if info["derniers"] else None,
    }
    return jsonify(payload), (200 if db_ok else 503)


@bp.route("/manifest.webmanifest")
def manifest():
    data = {
        "name": "TIC MASTER — Formation TIC",
        "short_name": "TIC MASTER",
        "description": "Plateforme de formation aux Technologies de l'Information et de la Communication.",
        "start_url": "/",
        "scope": "/",
        "display": "standalone",
        "orientation": "portrait-primary",
        "background_color": "#050b1d",
        "theme_color": "#060d20",
        "lang": "fr",
        "dir": "ltr",
        "categories": ["education", "productivity"],
        "icons": [
            {"src": url_for("static", filename="img/icon-192.png"), "sizes": "192x192", "type": "image/png", "purpose": "any maskable"},
            {"src": url_for("static", filename="img/icon-512.png"), "sizes": "512x512", "type": "image/png", "purpose": "any maskable"},
        ],
    }
    return Response(
        __import__("json").dumps(data),
        mimetype="application/manifest+json",
    )


@bp.route("/service-worker.js")
def service_worker():
    """Service worker minimal : coquille applicative hors-ligne, sans mise en cache des pages privées."""
    # Le nom du cache porte le build : à chaque livraison, l'ancien cache est
    # effacé et les élèves voient tout de suite le nouveau design.
    from ..version import BUILD

    js = """
const CACHE = 'ticmaster-' + __BUILD__;

const ASSETS = [
  '/static/css/app.css',
  '/static/js/app.js',
  '/static/img/logo.svg',
  '/static/img/icon-192.png'
];
self.addEventListener('install', (event) => {
  event.waitUntil(caches.open(CACHE).then((cache) => cache.addAll(ASSETS)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});
self.addEventListener('fetch', (event) => {
  const request = event.request;
  if (request.method !== 'GET') return;
  const url = new URL(request.url);
  if (url.origin !== location.origin) return;
  // Jamais de cache pour les pages dynamiques et l'API
  if (!url.pathname.startsWith('/static/')) return;
  // « stale-while-revalidate » : la version en cache s'affiche tout de suite et la
  // nouvelle (nouveau design mobile) est téléchargée en arrière-plan pour la visite suivante.
  event.respondWith(
    caches.match(request).then((cached) => {
      const network = fetch(request).then((response) => {
        const copy = response.clone();
        caches.open(CACHE).then((cache) => cache.put(request, copy));
        return response;
      }).catch(() => cached);
      return cached || network;
    })
  );
});
"""
    js = js.replace("__BUILD__", "'" + BUILD + "'")
    return Response(js, mimetype="application/javascript")


# --------------------------------------------------------------------------- #
# Référencement — robots.txt et sitemap.xml (V3.4)
# --------------------------------------------------------------------------- #
@bp.route("/robots.txt")
def robots():
    """Indique aux moteurs quoi explorer.

    Les espaces connectés sont fermés : ils n'ont aucun intérêt pour un moteur
    et renverraient de toute façon une page de connexion.
    """
    lignes = [
        "User-agent: *",
        "Allow: /$",
        "Allow: /decouvrir",
        "Allow: /a-propos",
        f"Disallow: /auth/",
        "Disallow: /espace",
        "Disallow: /admin",
        "Disallow: /messages",
        "Disallow: /api/",
        "Disallow: /static/releases/",
        "",
        f"Sitemap: {request.url_root.rstrip('/')}/sitemap.xml",
        "",
    ]
    return Response("\n".join(lignes), mimetype="text/plain")


@bp.route("/sitemap.xml")
def sitemap():
    """Carte du site : uniquement les pages publiques réellement indexables."""
    pages = [
        (url_for("public.index"), "daily", "1.0"),
        (url_for("public.discover"), "weekly", "0.8"),
        (url_for("public.about"), "monthly", "0.6"),
    ]
    entrees = "".join(
        f"  <url><loc>{request.url_root.rstrip('/')}{chemin}</loc>"
        f"<changefreq>{freq}</changefreq><priority>{prio}</priority></url>\n"
        for chemin, freq, prio in pages
    )
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           f"{entrees}</urlset>\n")
    return Response(xml, mimetype="application/xml")


@bp.route("/favicon.ico")
def favicon():
    try:
        return send_from_directory(
            current_app.static_folder, "img/icon-192.png", mimetype="image/png"
        )
    except Exception:  # pragma: no cover
        return Response(status=204)


# ===========================================================================
# Build 1.042.0 — « Créer mon compte » pour les personnes qui veulent aller
# en Allemagne.
# ===========================================================================
# Décision de conception, à ne pas modifier sans l'accord du fondateur :
# **la soumission ne crée aucun compte.** Elle dépose une demande que
# l'administration valide. C'est ce qui empêche n'importe qui d'entrer dans
# l'intranet, et c'est aussi la consigne « ne rien créer sans accord ».
#
# Les trois routes ci-dessous vivent dans le blueprint `public` : elles
# doivent répondre à un visiteur qui n'a jamais eu de session.
# ---------------------------------------------------------------------------
@bp.route("/inscription", methods=["GET", "POST"])
def inscription_allemagne():
    """Le formulaire complet d'inscription « Aller en Allemagne ».

    GET  : affiche les 22 champs, groupés en 4 sections, avec les repères du
           visa consultables sans compte.
    POST : valide, puis **dépose la demande** (statut `en_attente`) et renvoie
           vers la page de confirmation portant le numéro de dossier.
    """
    from .. import inscription_brouillon as brouillon
    from .. import inscriptions
    from ..security.core import client_ip, log_audit, limite_debit

    valeurs, erreurs = {}, {}
    message_erreurs = ""

    # Build 1.042.1 — décision du fondateur : « une personne qui a déjà fait une
    # inscription, quand elle clique sur créer mon compte, voit son état ».
    # Le téléphone du dernier dossier déposé depuis ce navigateur reste en
    # session : on renvoie alors vers le suivi, jamais vers un formulaire vide.
    if request.method == "GET" and not request.args.get("nouveau"):
        deja = session.get("inscription_telephone")
        if deja and inscriptions.par_telephone(deja) is not None:
            return redirect(url_for("public.inscription_suivi"))

    if request.method == "POST":
        # Plafond anti-abus : 5 dépôts par heure et par IP. Une famille qui
        # hésite peut se tromper deux fois ; un script n'a aucune raison de
        # déposer cinquante dossiers.
        refus = _plafond_inscription()
        if refus is not None:
            return refus

        # Champ piège : rempli = robot. On répond comme si tout allait bien
        # (un robot n'apprend rien) mais rien n'est enregistré. Un humain, lui,
        # ne remplit jamais un champ masqué en `aria-hidden`.
        if (request.form.get("site_web") or "").strip():
            return redirect(url_for("public.inscription_confirmee", reference="AA-0000"))

        donnees = {c["nom"]: request.form.get(c["nom"]) for c in inscriptions.CHAMPS}
        valeurs, erreurs = inscriptions.valider(donnees)

        if not erreurs:
            # Un dossier déjà déposé avec le même e-mail : on ne crée pas de
            # doublon, on renvoie vers le dossier existant.
            deja = inscriptions.deja_demande(valeurs.get("email", ""))
            if deja is not None:
                log_audit("inscription.doublon", target=deja.reference,
                          details=f"e-mail déjà déposé : {deja.email}")
                session["inscription_telephone"] = deja.telephone or ""
                return redirect(url_for("public.inscription_suivi"))

            demande = inscriptions.creer_demande(valeurs, ip=client_ip())
            log_audit("inscription.deposee", target=demande.reference,
                      details=f"{demande.nom_complet} · {demande.objectif} · "
                              f"{demande.niveau_allemand}")
            # Le téléphone devient la clé de suivi de ce navigateur.
            session["inscription_telephone"] = valeurs.get("telephone", "")
            session["inscription_reference"] = demande.reference
            return redirect(url_for("public.inscription_confirmee",
                                    reference=demande.reference))

        message_erreurs = inscriptions.resume_erreurs(erreurs)

    return render_template(
        "public/inscription_allemagne.html",
        groupes=inscriptions.sections(),
        choix=inscriptions.choix_pour_gabarit(),
        valeurs=valeurs,
        erreurs=erreurs,
        message_erreurs=message_erreurs,
        nb_champs=len(inscriptions.CHAMPS),
        # Build 1.042.5 — l'avancement et la sauvegarde de la saisie.
        avancement_libelle=brouillon.libelle_avancement(
            brouillon.etat_progression(inscriptions.CHAMPS, valeurs)),
        brouillon_cle=brouillon.CLE_BROUILLON,
        brouillon_jours=brouillon.DUREE_BROUILLON_JOURS,
        brouillon_champs=",".join(
            brouillon.champs_sauvegardables(inscriptions.CHAMPS)),
    )


def _plafond_inscription():
    """Renvoie une réponse 429 après 5 dépôts par heure, sinon None.

    Écrit à la main plutôt qu'avec `@limite_debit` : ce décorateur compte par
    *compte connecté*, or ici il n'y a jamais de compte — c'est l'adresse IP
    qui doit compter.
    """
    from flask import current_app

    from ..security.core import client_ip, log_audit

    ip = client_ip() or "inconnue"
    cles = current_app.extensions.setdefault("_inscriptions_ip", {})
    horodatages = cles.setdefault(ip, [])
    import time

    maintenant = time.time()
    horodatages[:] = [t for t in horodatages if maintenant - t < 3600]
    if len(horodatages) >= 5:
        log_audit("inscription.plafond", target=ip,
                  details="plus de 5 demandes en une heure depuis cette adresse")
        return render_template(
            "errors/429.html",
            message="Trop de demandes envoyées depuis cette connexion. "
                    "Réessaie dans une heure, ou écris-nous en indiquant déjà "
                    "ton numéro de dossier si tu en as un.",
        ), 429
    horodatages.append(maintenant)
    return None


@bp.route("/inscription/confirmee/<reference>")
def inscription_confirmee(reference: str):
    """Page de confirmation : le numéro de dossier, la suite, les repères.

    L'accès se fait par le numéro de dossier (`AA-2026-0007`), difficile à
    deviner : la page n'expose aucune donnée sensible, seulement le prénom,
    l'e-mail et le niveau — ce que la personne vient elle-même de saisir.
    """
    from ..models import DemandeInscription

    if reference == "AA-0000":            # réponse au champ piège : page neutre
        return render_template("errors/404.html"), 404

    demande = DemandeInscription.query.filter_by(reference=reference).first()
    if demande is None:
        return render_template(
            "errors/404.html",
            message=f"Aucun dossier ne porte le numéro « {reference} ». "
                    "Vérifie le numéro reçu à l'envoi de ta demande.",
        ), 404
    return render_template("public/inscription_confirmee.html", demande=demande)


# ===========================================================================
# Build 1.042.1 — « Mon dossier » : le suivi par le numéro de téléphone.
# ===========================================================================
# Demande du fondateur (18/11/2026) : « Enregistrer le téléphone qui a déjà
# fait une inscription et quand il clique sur créer mon compte, cela affiche
# (votre compte est en cours de validation), sinon (votre compte ne peut pas
# être accepté, contacter l'administrateur). »
#
# Le téléphone est la clé : c'est le seul identifiant que la personne a
# toujours avec elle, et celui que l'administration utilise déjà pour la
# joindre. Aucun statut n'est révélé si le numéro ne correspond pas : on ne
# confirme jamais l'existence d'un dossier à quelqu'un qui tape au hasard.
# ---------------------------------------------------------------------------
@bp.route("/inscription/suivi", methods=["GET", "POST"])
def inscription_suivi():
    """L'état du dossier, trouvé par le numéro de téléphone.

    GET  sans session : le formulaire de recherche (un seul champ).
    GET  avec la session : l'état du dossier de ce navigateur.
    POST : le numéro est vérifié, puis l'état est affiché.
    """
    from .. import inscriptions
    from ..models import User, ROLE_SUPER_ADMIN

    demande = None
    introuvable = False

    if request.method == "POST":
        telephone = (request.form.get("telephone") or "").strip()
        demande = inscriptions.par_telephone(telephone)
        if demande is None:
            introuvable = True
    else:
        if request.args.get("autre") == "1":
            session.pop("inscription_telephone", None)   # « ce n'est pas moi »
        telephone = session.get("inscription_telephone")
        if telephone:
            demande = inscriptions.par_telephone(telephone)

    # Le contact de l'administration : celui qui est déjà publié sur la page
    # « À propos ». Aucune adresse inventée.
    fondateur = User.query.filter_by(role=ROLE_SUPER_ADMIN).first()
    contact_admin_email = getattr(fondateur, "email", "") or ""

    return render_template(
        "public/inscription_suivi.html",
        demande=demande,
        suivi=inscriptions.suivi(demande) if demande is not None else None,
        introuvable=introuvable,
        contact_admin_email=contact_admin_email,
        valeurs={"telephone": request.form.get("telephone", "") if request.method == "POST" else ""},
    )
