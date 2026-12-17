# -*- coding: utf-8 -*-
"""Fabrique d'application — TIC MASTER Aupairworld MADA."""
from __future__ import annotations

import os
import secrets
from datetime import timedelta
from pathlib import Path

from flask import (
    Flask, abort, g, jsonify, make_response, redirect, render_template, request,
    session, url_for,
)
from werkzeug.exceptions import HTTPException

from .extensions import db
from .security.core import (
    csrf_token, load_current_user, validate_csrf, log_audit, client_ip,
)


def create_app(config_object: str | None = None) -> Flask:
    app = Flask(__name__, instance_relative_config=True)

    from config import Config, DevConfig, ProdConfig

    env = os.environ.get("FLASK_ENV", "production")
    if config_object == "dev" or (config_object is None and env == "development"):
        app.config.from_object(DevConfig)
    elif config_object == "testing":
        app.config.from_object(DevConfig)
        app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
        app.config["TESTING"] = True
        app.config["WTF_CSRF_ENABLED"] = False
    else:
        app.config.from_object(ProdConfig)

    app.config.setdefault("SITE_NAME", "TIC MASTER")
    app.config.setdefault("TZ_OFFSET", float(os.environ.get("TZ_OFFSET", "3")))
    app.config.setdefault("PRESENCE_ONLINE_SECONDS", 120)
    app.config.setdefault("SITE_TAGLINE", "")

    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    # Chemin absolu : indispensable pour send_from_directory (photos du fil)
    app.config["UPLOAD_FOLDER"] = str(Path(app.config["UPLOAD_FOLDER"]).resolve())
    Path(app.config["UPLOAD_FOLDER"]).mkdir(parents=True, exist_ok=True)

    db.init_app(app)

    # ---------------- Schéma ----------------
    # Les nouvelles tables (fil d'actualité, réactions, commentaires) doivent
    # exister sur les bases déjà en service. `create_all` est idempotent : il ne
    # crée que les tables manquantes et ne touche jamais aux données existantes.
    if app.config.get("AUTO_CREATE_SCHEMA", True):
        try:
            with app.app_context():
                from .schema import ensure_indexes, ensure_schema

                # Le cache des réglages est une variable de classe : il ne doit
                # jamais survivre à un redémarrage ni à une nouvelle base.
                try:
                    from .models import Setting
                    Setting.invalider()
                except Exception:      # pragma: no cover - jamais bloquant
                    pass

                applied = ensure_schema(app)
                if applied:
                    app.logger.info("Colonnes ajoutées à la base : %s", ", ".join(applied))
                ensure_indexes()

                # Build 1.043.0 — contenu du programme B1. Idempotent et non
                # destructeur : met à jour l'existant, archive l'ancien état,
                # ne supprime jamais une leçon ni un résultat d'apprenant.
                if not app.config.get("TESTING"):
                    try:
                        from .b1_chargement import (charger_examens,
                                                     charger_programme)

                        bilan = charger_programme()
                        # Build 1.044.0 — les deux examens blancs. Leur contenu
                        # vit dans sa propre table : une révision du sujet ne
                        # touche jamais l'historique des passations.
                        examens = charger_examens()
                        app.logger.info(
                            "Programme B1 chargé : %s modules, %s leçons, "
                            "%s exercices, %s examens blancs",
                            bilan.get("modules"), bilan["lecons"],
                            bilan["exercices"], len(examens))
                    except Exception:  # pragma: no cover
                        app.logger.exception("Chargement du programme B1 ignoré")

                # Build 1.056.0 — contenu du parcours A1. Mêmes garanties :
                # idempotent, non destructeur, aucune progression touchée.
                if not app.config.get("TESTING"):
                    try:
                        from .a1_chargement import charger_programme as charger_a1

                        bilan_a1 = charger_a1()
                        app.logger.info(
                            "Parcours A1 chargé : %s modules, %s leçons, %s exercices",
                            bilan_a1.get("modules"), bilan_a1["lecons"],
                            bilan_a1["exercices"])
                    except Exception:  # pragma: no cover
                        app.logger.exception("Chargement du parcours A1 ignoré")

                # Build 1.062.0 — contenu du parcours A2.1. Mêmes garanties :
                # idempotent, non destructeur, progression jamais touchée.
                if not app.config.get("TESTING"):
                    try:
                        from .a2_chargement import charger_programme as charger_a2

                        bilan_a2 = charger_a2()
                        app.logger.info(
                            "Parcours A2.1 chargé : %s modules, %s leçons, "
                            "%s exercices, %s évaluations",
                            bilan_a2.get("modules"), bilan_a2["lecons"],
                            bilan_a2["exercices"], bilan_a2["evaluations"])
                    except Exception:  # pragma: no cover
                        app.logger.exception("Chargement du parcours A2.1 ignoré")

                # Build 1.059.0 — compte de vérification du parcours A1.
                # Jamais actif pendant les tests ; sans mot de passe dans
                # l'environnement, le module ne fait rien du tout.
                if not app.config.get("TESTING"):
                    try:
                        from .a1_verification import assurer_compte_verification

                        rapport_verif = assurer_compte_verification()
                        app.logger.info(
                            "Compte de vérification A1 : %s", rapport_verif["raison"])
                    except Exception:  # pragma: no cover
                        app.logger.exception(
                            "Compte de vérification A1 ignoré")

                # V2.4 : les cinq matières fondatrices (TIC, Histoire-Géographie,
                # EPS, Anglais, Philosophie). Idempotent : ne s'exécute qu'une
                # fois, ne modifie ni ne supprime aucune donnée existante.
                try:
                    from .subjects_seed import ensure_subjects

                    matieres = ensure_subjects()
                    if matieres:
                        app.logger.info("Matières créées : %s", ", ".join(matieres))
                except Exception:  # pragma: no cover
                    app.logger.exception("Installation des matières ignorée")

                # V2.5 : programme des matières non-TIC (Histoire-Géographie,
                # EPS, Anglais, Philosophie). Une seule fois, matières vides
                # uniquement. Désactivé pendant les tests, qui créent leur
                # propre contenu et ne doivent pas dépendre de ce programme.
                if not app.config.get("TESTING"):
                    try:
                        from .subjects_seed import ensure_subject_content_once

                        nouveaux = ensure_subject_content_once()
                        if nouveaux:
                            app.logger.info("Programme des matières créé : %s",
                                            ", ".join(nouveaux))
                    except Exception:  # pragma: no cover
                        app.logger.exception("Programme des matières ignoré")

                # V3.6 build 1.005.4 — GLOBAL THEME EVENTS : les 7 univers
                # visuels livrés (futuristic, manga, gaming, galaxy, halloween,
                # christmas, legend). Idempotent : ne touche jamais aux
                # personnalisations déjà enregistrées par le fondateur.
                try:
                    from .visual_events import ensure_themes

                    univers = ensure_themes()
                    if univers:
                        app.logger.info("Univers visuels installés : %s", ", ".join(univers))
                except Exception:  # pragma: no cover
                    app.logger.exception("Installation des univers visuels ignorée")

                # V2.8 : une catégorie par matière (« Histoire » pour
                # Histoire-Géographie, « Grammaire » pour Anglais…). Idempotent :
                # ne crée que ce qui manque, ne supprime et ne renomme rien.
                if not app.config.get("TESTING"):
                    try:
                        from .categories_seed import ensure_categories

                        categories = ensure_categories()
                        if categories:
                            app.logger.info("Catégories créées : %s", ", ".join(categories))
                    except Exception:  # pragma: no cover
                        app.logger.exception("Installation des catégories ignorée")

                # V2.2 : les notifications enregistrées avant le nettoyage du
                # texte (balises, scripts) sont assainies une fois pour toutes.
                # Aucune ligne n'est supprimée, seul le texte est corrigé.
                try:
                    from .notifications import sanitize_rows

                    corrigees = sanitize_rows()
                    if corrigees:
                        app.logger.info("Notifications nettoyées : %s", corrigees)
                except Exception:  # pragma: no cover
                    app.logger.exception("Nettoyage des anciennes notifications ignoré")
        except Exception:  # pragma: no cover - une base injoignable ne doit pas bloquer le boot
            app.logger.exception("Mise à niveau du schéma ignorée (base indisponible ?)")

    # ---------------- Icônes (V2.6) ----------------
    # Les gabarits peuvent afficher une icône du jeu SVG, un emoji ou une image
    # envoyée par le fondateur : {{ icone(matiere, 18) }}
    from .icons import EMOJI_SUGGESTIONS, render_icon
    from .models import Module as _Module

    @app.template_global()
    def icone(entity, size=20, default=""):
        defaut = default or ("book-open" if isinstance(entity, _Module) else "book")
        return render_icon(entity, size, defaut)

    # V3.5 — icônes cohérentes des catégories (SVG au trait) : {{ categorie_icone(c, 16) }}
    from .navigation import icone_categorie, icone_matiere

    @app.template_global()
    def categorie_icone(categorie, taille=16):
        return icone_categorie(categorie, taille)

    @app.template_global()
    def matiere_icone(matiere, taille=16):
        return icone_matiere(matiere, taille)

    @app.template_global()
    def emojis_proposes():
        return EMOJI_SUGGESTIONS

    # ---------------- Hooks ----------------
    @app.before_request
    def _load_user_and_guard():
        g.csp_nonce = secrets.token_urlsafe(16)
        g.user = load_current_user()
        # Protection CSRF sur toutes les requêtes mutantes
        if request.method not in ("GET", "HEAD", "OPTIONS", "TRACE"):
            if not validate_csrf():
                if request.path.startswith("/api/"):
                    return jsonify({"ok": False, "error": "Jeton CSRF invalide ou expiré. Rechargez la page."}), 400
                return render_template("errors/400.html", message="Jeton de sécurité invalide ou expiré. Merci de recharger la page."), 400
        # Mode « mise à jour du site » (les administrateurs ne sont jamais bloqués)
        from .maintenance import blocks as maintenance_blocks, state as maintenance_state

        maint = maintenance_state()
        if maint["active"] and maintenance_blocks(request.path, getattr(g, "user", None)):
            if request.path.startswith("/api/"):
                return jsonify({
                    "ok": False,
                    "error": "maintenance",
                    "message": maint["message"],
                }), 503
            response = make_response(
                render_template(
                    "errors/maintenance.html",
                    info=maint,
                    requested_path=request.path,
                ),
                503,
            )
            response.headers["Retry-After"] = "300"
            return response

        # Force le changement de mot de passe initial
        if getattr(g, "user", None) and g.user.must_change_password:
            allowed = ("/auth/", "/static/", "/deconnexion", "/a-propos")
            if not any(request.path.startswith(p) for p in allowed):
                if request.path.startswith("/api/"):
                    return jsonify({"ok": False, "error": "Changement de mot de passe requis."}), 428
                return redirect(url_for("auth.change_password"))

    # ---------------- Identité du fondateur (build 1.041.3) ----------------
    # Le fondateur a demandé que son compte porte le nom « Aupairworld MADA »
    # et la photo officielle. On l'applique une seule fois, au premier appel,
    # et seulement pour les comptes super administrateur : aucune autre donnée
    # n'est touchée et l'identifiant de connexion reste le même.
    @app.before_request
    def _identite_du_fondateur():
        if getattr(app, "_identite_fondateur_faite", False):
            return None
        app._identite_fondateur_faite = True
        try:
            from .extensions import db as _db
            from .models import ROLE_SUPER_ADMIN, User

            for compte in User.query.filter_by(role=ROLE_SUPER_ADMIN).all():
                change = False
                if (compte.full_name or "").strip() != "Aupairworld MADA":
                    compte.full_name = "Aupairworld MADA"
                    change = True
                if (compte.avatar_filename or "").strip() != "fondateur.webp":
                    compte.avatar_filename = "fondateur.webp"
                    compte.avatar_data = None          # la photo est livrée avec le site
                    change = True
                if change:
                    _db.session.add(compte)
            _db.session.commit()
        except Exception:  # pragma: no cover — jamais bloquant pour une page
            try:
                from .extensions import db as _db
                _db.session.rollback()
            except Exception:
                pass
        return None

    # ---------------- Ressources statiques versionnées --------------------
    # Chaque URL de /static porte ?v=<build>. Les fichiers peuvent alors être
    # mis en cache un an (voir l'en-tête posé ci-dessous) tout en étant
    # remplacés instantanément à chaque livraison : l'URL change avec le build.
    from .version import BUILD as _BUILD

    _url_for_flask = app.jinja_env.globals["url_for"]

    def _url_for_versionne(endpoint, **values):
        url = _url_for_flask(endpoint, **values)
        # Les URL absolues (Open Graph, e-mails, sitemap) restent nues : certains
        # robots de partage n'aiment pas les paramètres, et elles ne sont pas
        # mises en cache longue durée.
        externe = values.get("_external") or values.get("_scheme")
        if endpoint == "static" and not externe and "v" not in values and "?" not in url:
            url = f"{url}?v={_BUILD}"
        return url

    app.jinja_env.globals["url_for"] = _url_for_versionne

    # ---------------- Bouclier ----------------
    from . import bouclier

    @app.before_request
    def _bouclier():
        """Filtre appliqué avant toute vue : un balayage connu n'atteint
        jamais le code de l'application."""
        chemin = request.path or "/"

        if bouclier.extension_interdite(chemin):
            bouclier.noter_balayage()
            log_audit("bouclier.extension", target=chemin[:120],
                      details=bouclier.ip_reelle())
            abort(404)

        if bouclier.en_quarantaine(chemin):
            return ("Trop de requêtes inhabituelles. Réessayez dans quelques "
                    "minutes.", 429)

        if bouclier.est_balayage(chemin):
            n = bouclier.noter_balayage()
            log_audit("bouclier.balayage", target=chemin[:120],
                      details=f"{bouclier.ip_reelle()} — {n}e tentative")
            abort(404)

    @app.after_request
    def _security_headers(response):
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
        response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        response.headers.setdefault("Permissions-Policy", "geolocation=(), microphone=(), camera=()")
        response.headers.setdefault(
            "Content-Security-Policy",
            f"default-src 'self'; "
            f"img-src 'self' data: blob: https:; "
            f"media-src 'self' https:; "
            f"style-src 'self' 'unsafe-inline'; "
            f"script-src 'self' 'nonce-{getattr(g, 'csp_nonce', '')}'; "
            f"font-src 'self' data:; "
            f"connect-src 'self'; "
            f"frame-ancestors 'self'; "
            f"base-uri 'self'; "
            f"form-action 'self'",
        )
        if response.mimetype == "text/html":
            response.headers.setdefault("Cache-Control", "no-store, max-age=0")
        if request.path.startswith("/static/"):
            if request.args.get("v") == _BUILD:
                # URL empreintée : le contenu ne peut plus changer sous ce nom.
                response.headers["Cache-Control"] = "public, max-age=31536000, immutable"
            else:
                response.headers.setdefault("Cache-Control", "no-cache")
        if request.is_secure:
            response.headers.setdefault("Strict-Transport-Security", "max-age=31536000; includeSubDomains")
        return response


    # ---------------- Blueprints ----------------
    from .blueprints.auth import bp as auth_bp
    from .blueprints.bienvenue import bp as bienvenue_bp
    from .blueprints.public import bp as public_bp
    from .blueprints.user import bp as user_bp
    from .blueprints.admin import bp as admin_bp
    from .blueprints.learning import bp as learning_bp
    from .blueprints.social import bp as social_bp
    from .blueprints.exam import bp as exam_bp
    from .blueprints.notifications import bp as notifications_bp
    from .attachments import bp as attachments_bp
    from .palette import bp as palette_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(bienvenue_bp)
    app.register_blueprint(public_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(learning_bp)
    app.register_blueprint(social_bp)
    app.register_blueprint(exam_bp)
    app.register_blueprint(notifications_bp)
    app.register_blueprint(attachments_bp)
    app.register_blueprint(palette_bp)

    # V3.6 — ACTUALITÉS : le réseau social éducatif de la plateforme.
    from .blueprints.actualites import bp as actualites_bp
    app.register_blueprint(actualites_bp)

    # V3.6 build 1.005.4 — ÉVÉNEMENTS VISUELS GLOBAUX (GLOBAL THEME EVENTS).
    from .blueprints.evenements import bp as evenements_bp
    app.register_blueprint(evenements_bp)

    # V3.6 build 1.005.7 — « Gestion des images » : bannière d'accueil.
    from .blueprints.images_admin import bp as images_bp
    app.register_blueprint(images_bp)

    # Build 1.007.0 — DEVOIRS : publication par les professeurs, dépôt par les élèves.
    from .blueprints.devoirs import bp as devoirs_bp
    app.register_blueprint(devoirs_bp)

    # Build 1.008.0 — TABLEAU DE BORD CRÉATIF (seconde présentation, aucune
    # route existante modifiée : /espace reste le tableau de bord historique).
    from .blueprints.creatif import bp as creatif_bp
    app.register_blueprint(creatif_bp)

    # Build 1.009.0 — BIBLIOTHÈQUE NUMÉRIQUE : catalogue, dépôt, téléchargement protégé.
    from .blueprints.bibliotheque import bp as bibliotheque_bp
    app.register_blueprint(bibliotheque_bp)

    # Build 1.009.0 — EMPLOI DU TEMPS : créneaux, vue semaine, export .ics.
    from .blueprints.emploi_du_temps import bp as emploi_bp
    app.register_blueprint(emploi_bp)

    # Build 1.038.0 — ALLER EN ALLEMAGNE 🇩🇪 : parcours Au Pair et cours
    # d'allemand. Aucune route existante n'est modifiée : le module vit sous
    # son propre préfixe /allemagne et n'ajoute que des tables neuves.
    from .blueprints.allemagne import bp as allemagne_bp
    app.register_blueprint(allemagne_bp)

    # Build 1.043.0 — PROGRAMME D'ALLEMAND B1 : leçons, exercices et quatre
    # compétences, sous /allemagne/b1. Séparé du parcours A1/A2 existant :
    # aucune route, aucun gabarit, aucune table n'est réutilisé de force.
    from .blueprints.b1 import bp as b1_bp
    app.register_blueprint(b1_bp)

    # Build 1.056.0 — PARCOURS D'ALLEMAND A1 : les douze chapitres du niveau,
    # leurs leçons et leurs exercices, sous /allemagne/a1. Deux espaces
    # strictement séparés (LEÇON / EXERCICE). Tables propres (`a1_`), routes
    # propres : rien de l'existant n'est modifié.
    from .blueprints.a1 import bp as a1_bp
    app.register_blueprint(a1_bp)

    # Build 1.062.0 — PARCOURS D'ALLEMAND A2.1 : les quatorze unités du manuel
    # Pluspunkt Deutsch (Leben in Deutschland, Teilband 1), les stations de
    # révision et HÖREN UND AUSSPRACHE, sous /allemagne/a2. Tables propres
    # (`a2_`), gabarits propres, garde d'accès par niveau : rien de l'existant
    # n'est modifié.
    from .blueprints.a2 import bp as a2_bp
    app.register_blueprint(a2_bp)

    # Build 1.040.0 — GESTION DES ÉTUDIANTS DEUTSCH : espace Super Admin
    # (création, rôle, niveau, autorisations exceptionnelles, suspension).
    # Il vit sous /admin/deutsch et ne touche à aucune route existante.
    from .blueprints.deutsch_admin import bp as deutsch_admin_bp
    app.register_blueprint(deutsch_admin_bp)

    # Build 1.040.0 — la garde des accès allemands tourne **après** le chargement
    # de l'utilisateur : un compte Deutsch ne peut ouvrir ni les six espaces
    # scolaires, ni la Battle Étudiants, même par URL directe ou par API.
    from .deutsch_acces import installer_garde
    installer_garde(app)

    # Constantes utiles aux gabarits des actualités (une seule source de vérité).
    from .models import (
        FEED_FILTERS as _FILTRES, POST_KINDS as _TYPES, REACTION_KINDS as _REACTIONS,
        REACTION_LABELS as _LABELS, REACTION_UI as _UI, POST_MAX_MEDIA as _MAX_MEDIA,
        POST_IMAGE_MAX_BYTES as _IMG, POST_VIDEO_MAX_BYTES as _VID, POST_DOC_MAX_BYTES as _DOC,
        STORY_TTL_HOURS as _TTL,
    )

    @app.template_global()
    def filtres_actualites():
        return _FILTRES

    @app.template_global()
    def types_actualites():
        return _TYPES

    @app.template_global()
    def reactions_actualites():
        return [{"kind": k, "emoji": _REACTIONS[k], "label": _LABELS[k]} for k in _UI]

    @app.template_global()
    def emoji_reaction(kind):
        return _REACTIONS.get(kind, "•")

    @app.template_global()
    def reaction_label(kind):
        return _LABELS.get(kind, "J'aime")

    @app.template_global()
    def limites_actualites():
        return {"medias": _MAX_MEDIA, "image_mo": _IMG // (1024 * 1024),
                "video_mo": _VID // (1024 * 1024), "doc_mo": _DOC // (1024 * 1024),
                "story_heures": _TTL}

    # ---------------- Veille 24 h/24 ----------------
    # Sur PythonAnywhere (toujours en ligne) un fil discret appelle /sante de
    # Render toutes les 5 minutes : le service gratuit ne s'endort plus, le site
    # reste joignable à n'importe quelle heure. Ailleurs : aucun effet.
    from . import veille
    veille.start()

    # ---------------- Template helpers ----------------
    from .notifications import recent as recent_notifications, unread_count as unread_notifications

    # ---------------- Protection des captures (V2.9) ----------------
    # Le réglage est lu à chaque requête : l'interrupteur du fondateur prend
    # effet immédiatement, sans redémarrage du serveur.
    from .settings_service import capture_guard_active as capture_guard_enabled

    # Pages imprimables même quand la protection est active : un bulletin ou une
    # liste de classe doivent pouvoir être imprimés/signés par les familles.
    PRINT_ENDPOINTS = frozenset({
        "user.my_bulletin",
        "admin.bulletins",
        "admin.class_list",
        "admin.student_sheet",
    })

    def role_of(user):
        return getattr(user, "role", None) if user else None

    def devoirs_a_rendre(user):
        """Nombre de devoirs publiés encore à rendre (0 pour le personnel).

        Build 1.026.0 — sert uniquement à afficher une pastille sur l'onglet
        « Devoirs ». Toute erreur renvoie 0 : une pastille ne doit jamais
        empêcher l'affichage d'une page.
        """
        if not user or getattr(user, "is_admin", False):
            return 0
        try:
            from .blueprints.devoirs import _compter_a_rendre
            return _compter_a_rendre(user)
        except Exception:  # pragma: no cover - jamais bloquant
            return 0

    def copies_a_noter(user):
        """Copies rendues qui attendent une note (0 pour un élève).

        Build 1.027.0 — alimente la pastille de l'onglet « Devoirs » du
        professeur et du fondateur : le travail qui attend, là où il regarde.
        Aucune donnée inventée : uniquement les rendus réellement déposés et
        pas encore notés, parmi les devoirs que cette personne peut noter.
        """
        if not user or not getattr(user, "is_admin", False):
            return 0
        try:
            from .devoirs import peut_noter
            from .models import Assignment, AssignmentSubmission

            rendus = (AssignmentSubmission.query
                      .filter(AssignmentSubmission.score.is_(None)).all())
            return sum(1 for r in rendus
                       if r.assignment and peut_noter(user, r.assignment))
        except Exception:  # pragma: no cover - jamais bloquant
            return 0

    @app.context_processor
    def inject_globals():
        from .levels import level_choices, module_level_choices
        from .messaging import etiquette_classe, peut_ecrire
        from .models import (LEVEL_ALL_LABEL, REACTION_KINDS, REACTION_LABELS, ROLE_LABELS,
                             SCHOOL_LEVELS, normalize_level)
        from .utils import render_content, human_size

        def fmt_dt(value, fmt="%d/%m/%Y %H:%M"):
            if not value:
                return "—"
            offset = app.config.get("TZ_OFFSET", 0)
            return (value + timedelta(hours=offset)).strftime(fmt)

        def fmt_date(value):
            return fmt_dt(value, "%d/%m/%Y")

        def pluriel(nombre, singulier, pluriel_mot=None):
            """Accord simple : « 1 évaluation », « 0 évaluation », « 2 évaluations ».

            Build 1.026.0 — corrige les « 0 module(s) validé(s) » et
            « 1 évaluation(s) » qui donnaient un air d'admin à l'espace élève.
            """
            try:
                n = int(nombre or 0)
            except (TypeError, ValueError):
                return singulier
            if n > 1:
                return pluriel_mot or (singulier + "s")
            return singulier

        def accord(nombre):
            """Suffixe d'accord : « 1 session », « 2 sessions ».

            Build 1.027.0 — remplace les « 2 session(s) », « 0 évaluation(s) »,
            « 4 compte(s) actif(s) » qui restaient dans vingt-quatre écrans
            d'administration. Aucun changement de données : du texte, seulement.
            """
            try:
                n = int(nombre or 0)
            except (TypeError, ValueError):
                return ""
            return "s" if n > 1 else ""

        def time_ago(value):
            if not value:
                return "jamais"
            from .models import utcnow
            delta = utcnow() - value
            s = int(delta.total_seconds())
            if s < 60:
                return "à l'instant"
            if s < 3600:
                return f"il y a {s // 60} min"
            if s < 86400:
                return f"il y a {s // 3600} h"
            if s < 2592000:
                return f"il y a {s // 86400} j"
            return fmt_date(value)

        from datetime import datetime as _dt

        from .maintenance import state as maintenance_state
        # V3.6 build 1.005.4 — univers visuel actif (jamais bloquant : si la
        # base est indisponible, la plateforme garde son design habituel).
        evenement = {}
        try:
            from . import visual_events as _ve

            _theme = _ve.resolve()
            _slot = _ve.background_slot(_theme) if _theme else ""
            evenement = {
                "evenement_visuel": _theme,
                "evenement_cle": _theme["key"] if _theme else "",
                "evenement_apercu": bool(_theme and _theme.get("preview")),
                "evenement_style": _ve.style_vars(_theme, _slot, _ve.background_opacity(_theme)),
                "evenement_effets": _ve.effect_url(_theme),
                "evenement_bandeau": _ve.banner(_theme),
                "evenement_version": _ve.state()["version"],
                "evenement_fond": bool(_slot),
            }
        except Exception:  # pragma: no cover - ne casse jamais une page
            evenement = {}

        # Build 1.042.0 — le compteur de demandes d'inscription en attente,
        # affiché dans le menu. Zéro requête pour un visiteur ou un élève :
        # seuls les administrateurs le lisent.
        _inscriptions_en_attente = 0
        _u = g.get("user")
        if _u is not None and getattr(_u, "is_admin", False):
            try:
                from .models import DemandeInscription
                _inscriptions_en_attente = DemandeInscription.query.filter_by(
                    statut="en_attente").count()
            except Exception:  # pragma: no cover - une page ne casse jamais pour un badge
                _inscriptions_en_attente = 0

        return dict(
            **evenement,
            inscriptions_en_attente=_inscriptions_en_attente,
            year=_dt.now().year,
            maintenance=maintenance_state(),
            csrf_token=csrf_token,
            csp_nonce=getattr(g, "csp_nonce", ""),
            current_user=g.get("user"),
            site_name=app.config["SITE_NAME"],
            site_tagline=app.config.get("SITE_TAGLINE", ""),
            role_labels=ROLE_LABELS,
            reaction_kinds=REACTION_KINDS,
            reaction_labels=REACTION_LABELS,
            fmt_dt=fmt_dt,
            fmt_date=fmt_date,
            pluriel=pluriel,
            accord=accord,
            time_ago=time_ago,
            veille=veille.etat(),
            notifications_non_lues=(unread_notifications(g.get("user")) if g.get("user") else 0),
            devoirs_a_rendre_count=devoirs_a_rendre(g.get("user")),
            copies_a_noter_count=copies_a_noter(g.get("user")),
            notifications_recentes=(recent_notifications(g.get("user")) if g.get("user") else []),
            is_admin_area=request.path.startswith(("/admin", "/gestion")),
            render_content=render_content,
            human_size=human_size,
            # V2.9 — protection des captures d'écran, réglée par le fondateur.
            # `print_endpoints` : pages où l'impression reste autorisée (le
            # bulletin et les listes officielles sont faits pour être imprimés).
            capture_guard=capture_guard_enabled(role_of(g.get("user"))),
            print_endpoints=PRINT_ENDPOINTS,
            # V3.3 — niveaux scolaires disponibles dans tous les gabarits
            school_levels=SCHOOL_LEVELS,
            level_choices=level_choices,
            normalize_level=normalize_level,
            # V3.3 build 01 — qui peut écrire à qui (messagerie)
            peut_ecrire=peut_ecrire,
            etiquette_classe=etiquette_classe,
            module_level_choices=module_level_choices,
            level_all_label=LEVEL_ALL_LABEL,
            # Build 1.041.3 — la signature et la fiche du fondateur ouvrent sa
            # page publique (réglée dans config.LIEN_FONDATEUR, jamais figée
            # dans un gabarit).
            lien_fondateur=app.config.get("LIEN_FONDATEUR", ""),
        )

    # ---------------- Erreurs ----------------
    @app.errorhandler(400)
    def _400(e):
        return render_template("errors/400.html", message=getattr(e, "description", "")), 400

    @app.errorhandler(403)
    def _403(e):
        log_audit("security.forbidden", target=request.path, details=f"ip={client_ip()}")
        return render_template("errors/403.html"), 403

    @app.errorhandler(404)
    def _404(e):
        return render_template("errors/404.html"), 404

    @app.errorhandler(413)
    def _413(e):
        return render_template("errors/400.html", message="Fichier trop volumineux (limite dépassée)."), 413

    @app.errorhandler(429)
    def _429(e):
        return render_template("errors/400.html", message="Trop de requêtes. Merci de patienter quelques instants."), 429

    @app.errorhandler(Exception)
    def _500(e):
        if isinstance(e, HTTPException):
            return e
        # Une référence courte relie la page affichée au journal serveur : le
        # fondateur peut la citer, l'équipe retrouve la trace exacte.
        reference = secrets.token_hex(4)
        app.logger.exception(
            "ERREUR %s | %s %s | utilisateur=%s | ip=%s",
            reference, request.method, request.path,
            getattr(getattr(g, "user", None), "username", "anonyme"), client_ip(),
        )
        db.session.rollback()
        try:
            log_audit("erreur.500", target=request.path, details=f"ref={reference}")
        except Exception:  # pragma: no cover - le journal ne doit jamais masquer l'erreur
            app.logger.exception("Journalisation de l'erreur 500 impossible")
        reponse = make_response(render_template("errors/500.html"), 500)
        reponse.headers["X-Erreur-Ref"] = reference
        return reponse

    @app.cli.command("init-db")
    def init_db_command():
        """Crée toutes les tables."""
        db.create_all()
        print("Base de données initialisée.")

    return app
