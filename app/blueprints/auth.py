# -*- coding: utf-8 -*-
"""Authentification : connexion, déconnexion, mots de passe."""
from __future__ import annotations

import hashlib
import secrets
from datetime import timedelta

from flask import (
    Blueprint, current_app, flash, g, redirect, render_template, request, session, url_for, make_response,
)

from ..extensions import db
from ..models import (
    User, PasswordResetRequest, utcnow, STATUS_ACTIVE,
)
from ..security.core import (
    client_ip, create_auth_session, limiter, log_audit, login_required,
    password_errors, password_ok, revoke_all_sessions, revoke_session, safe_next_url,
)
from ..security.hashing import hash_password, verify_password

bp = Blueprint("auth", __name__, url_prefix="/auth")

GENERIC_ERROR = "Identifiant ou mot de passe incorrect."
LOCKED_ERROR = "Compte temporairement verrouillé après plusieurs tentatives. Réessayez dans quelques minutes."

# Hash factice pour égaliser le temps de réponse quand le compte n'existe pas.
_DUMMY_HASH = hash_password(secrets.token_urlsafe(16))


# Rang d'une correspondance : plus le chiffre est petit, plus la colonne est
# parlante pour la personne qui tape. L'identifiant passe avant le pseudo.
_RANG_IDENTIFIANT, _RANG_PSEUDO, _RANG_EMAIL, _RANG_NOM, _RANG_SOUPLE = 0, 1, 2, 3, 4

AMBIGU_ERROR = ("Plusieurs comptes peuvent correspondre à cette saisie. "
                "Connectez-vous avec votre identifiant de connexion.")


def _exact_candidates(identifier: str) -> list[tuple[User, int]]:
    """Comptes dont l'identifiant, le pseudo, l'e-mail ou le nom collent exactement.

    Les majuscules ne comptent pas. Chaque compte revient **une seule fois**,
    avec le rang de sa meilleure correspondance (identifiant avant pseudo,
    pseudo avant e-mail, e-mail avant nom complet). La liste est triée : la
    correspondance la plus parlante d'abord, puis par ancienneté de compte.
    """
    identifier = (identifier or "").strip()
    if not identifier or len(identifier) > 190:
        return []

    low = identifier.lower()
    rangs: dict[int, tuple[User, int]] = {}
    colonnes = ((User.username, _RANG_IDENTIFIANT), (User.pseudo, _RANG_PSEUDO),
                (User.email, _RANG_EMAIL), (User.full_name, _RANG_NOM))
    for colonne, rang in colonnes:
        try:
            lignes = User.query.filter(db.func.lower(colonne) == low).limit(20).all()
        except Exception:                      # colonne absente d'une très vieille base
            lignes = []
        for user in lignes:
            if user.id not in rangs or rang < rangs[user.id][1]:
                rangs[user.id] = (user, rang)
    return sorted(rangs.values(), key=lambda paire: (paire[1], paire[0].id))


def _tolerant_candidates(identifier: str, exclus: set[int] | None = None) -> list[tuple[User, int]]:
    """Comptes trouvés en ignorant accents, espaces, points, tirets et l'ordre des mots.

    « Rado Andria », « rado-andria » et « RADO ANDRIA » désignent la même
    personne ; « Andria Rado » aussi. La comparaison porte sur l'identifiant,
    le **pseudo** et le nom complet. Renvoie **tous** les comptes possibles :
    c'est le mot de passe qui tranchera ensuite.
    """
    from ..security.core import identifier_words, normalize_identifier

    identifier = (identifier or "").strip()
    cible = normalize_identifier(identifier)
    if not cible:
        return []
    mots = identifier_words(identifier)

    exclus = exclus or set()
    trouves: list[tuple[User, int]] = []
    # Seules les quatre colonnes utiles sont lues : pas d'objets complets.
    lignes = db.session.query(User.id, User.username, User.full_name, User.pseudo).limit(20000).all()
    for uid, username, full_name, pseudo in lignes:
        if uid in exclus:
            continue
        if cible in (normalize_identifier(username), normalize_identifier(full_name),
                     normalize_identifier(pseudo)) or (mots and mots == identifier_words(full_name)):
            user = db.session.get(User, uid)
            if user:
                trouves.append((user, _RANG_NOM if (mots and mots == identifier_words(full_name))
                                else _RANG_SOUPLE))
    return trouves


def _find_user(identifier: str) -> User | None:
    """Retrouve **un** compte probable à partir de la saisie (mot de passe oublié).

    La connexion, elle, ne s'en sert pas : elle teste le mot de passe sur
    **tous** les comptes possibles (voir `attempt_login`). Ici, on n'a pas de
    mot de passe pour trancher, on retient donc la meilleure correspondance
    exacte, sinon la seule correspondance tolérante.
    """
    exacts = _exact_candidates(identifier)
    if exacts:
        return exacts[0][0]
    tolerants = _tolerant_candidates(identifier)
    if len(tolerants) == 1:
        return tolerants[0][0]
    return None


def _password_fits(user: User, essais: list[str]) -> bool:
    """Le mot de passe correspond-il à ce compte ? (`essais` : saisie, puis sans espaces de bord)"""
    for essai in essais:
        ok, _ = verify_password(user.password_hash, essai)
        if ok:
            return True
    return False


def _correspondants(candidats: list[tuple[User, int]], essais: list[str]) -> list[tuple[User, int]]:
    """Parmi les comptes possibles, ceux dont le mot de passe est réellement correct."""
    return [(user, rang) for user, rang in candidats if _password_fits(user, essais)]


def _set_auth_cookie(response, token: str, remember: bool = False):
    """Pose le cookie de session.

    « Se souvenir de moi » : le jeton reste identique mais vit 30 jours côté
    serveur (session révocable) et le cookie devient persistant. Sans cette
    case, le cookie est un cookie de session : il disparaît à la fermeture
    du navigateur et expire au bout de 8 h côté serveur.
    """
    name = current_app.config.get("AUTH_COOKIE_NAME", "tic_auth")
    options = dict(
        httponly=True,
        secure=bool(current_app.config.get("SESSION_COOKIE_SECURE")),
        samesite="Lax",
        path="/",
    )
    if remember:
        hours = current_app.config.get("AUTH_REMEMBER_HOURS", 720)
        options["max_age"] = hours * 3600
    response.set_cookie(name, token, **options)
    return response


def attempt_login(identifier: str, password: str, remember: bool = False) -> dict:
    """Vérifie un couple identifiant / mot de passe.

    Utilisé à la fois par la page de connexion (/auth/connexion) et par le
    formulaire intégré à l'accueil : une seule implémentation, donc une seule
    politique de sécurité (limitation, verrouillage, messages génériques).

    Retourne un dictionnaire :
      {"status": "ok", "user": ..., "token": ...}
      {"status": "error", "error": "..."}
      {"status": "limited", "message": "..."}
    """
    identifier = (identifier or "").strip()
    password = password or ""

    # --- 1. Anti-force brute par adresse IP ---
    # Seules les *erreurs* comptent : une classe entière derrière le même routeur
    # peut donc se connecter en même temps, même après plusieurs fautes de frappe.
    # Un mot de passe correct n'est jamais bloqué par cette limite.
    ip_key = f"login:ip:{client_ip()}"
    window = current_app.config.get("LOGIN_IP_WINDOW_MINUTES", 10) * 60
    ip_limit = current_app.config.get("LOGIN_IP_MAX_ATTEMPTS", 40)
    if limiter.blocked(ip_key, ip_limit, window):
        log_audit("auth.rate_limited", target=identifier[:60], details=f"ip={client_ip()}")
        return {
            "status": "limited",
            "message": "Trop d'échecs de connexion depuis cet appareil. Patientez quelques minutes.",
        }

    if not identifier or not password:
        return {"status": "error", "error": "Veuillez renseigner votre identifiant et votre mot de passe."}

    # Tolérance mobile : un clavier ajoute souvent une espace en fin de saisie.
    # On essaie la saisie exacte puis, seulement si elle diffère, sans les espaces
    # de bord — un mot de passe volontairement entouré d'espaces reste valable.
    essais = [password]
    if password.strip() and password.strip() != password:
        essais.append(password.strip())

    # --- 2. Qui est-ce ? C'est le mot de passe qui répond -----------------
    # Plusieurs comptes peuvent être désignés par la même saisie (le pseudo de
    # l'un est l'identifiant de l'autre, deux élèves ont choisi le même pseudo,
    # un nom s'écrit avec ou sans tiret…). On teste donc le mot de passe sur
    # chacun : un pseudo partagé ne peut jamais empêcher une connexion légitime.
    candidats = _exact_candidates(identifier)
    correspondants = _correspondants(candidats, essais)

    if not correspondants:
        # Les écritures « libres » (accents, espaces, tirets, ordre des mots)
        # ne sont explorées que si nécessaire : la connexion ordinaire reste rapide.
        deja = {user.id for user, _ in candidats}
        tolerants = _tolerant_candidates(identifier, exclus=deja)
        correspondants = _correspondants(tolerants, essais)
        candidats = candidats + tolerants

    if not correspondants:
        # Personne n'a ce mot de passe : temps de réponse constant, puis échec.
        if not candidats:
            verify_password(_DUMMY_HASH, password)
        limiter.hit(ip_key, ip_limit, window)
        principal = candidats[0][0] if candidats else None
        if principal is None:
            log_audit("auth.failed", target=identifier[:60], details="compte inconnu")
            return {"status": "error", "error": GENERIC_ERROR}
        principal.failed_attempts = (principal.failed_attempts or 0) + 1
        if principal.failed_attempts >= current_app.config.get("LOGIN_MAX_ATTEMPTS", 5):
            principal.locked_until = utcnow() + timedelta(
                minutes=current_app.config.get("LOGIN_LOCK_MINUTES", 15)
            )
            principal.failed_attempts = 0
            log_audit("auth.locked", target=principal.username, details="seuil atteint")
            db.session.commit()
            return {"status": "error", "error": LOCKED_ERROR}
        log_audit("auth.failed", target=principal.username,
                  details=f"tentative {principal.failed_attempts}")
        db.session.commit()
        return {"status": "error", "error": GENERIC_ERROR}

    # Un compte utilisable d'abord : un compte verrouillé ou suspendu ne doit
    # pas barrer la route à un homonyme valide.
    utilisables = [(user, rang) for user, rang in correspondants
                   if user.status == STATUS_ACTIVE and not user.is_locked()]
    if utilisables:
        # L'identifiant de connexion est le nom « officiel » : s'il correspond
        # exactement, il l'emporte sur un simple pseudo ou une écriture libre.
        identifiants = [user for user, rang in utilisables if rang == _RANG_IDENTIFIANT]
        if len(identifiants) == 1:
            user = identifiants[0]
        elif len(utilisables) > 1:
            # Deux comptes différents, même mot de passe, même saisie :
            # impossible de savoir qui est là. On ne devine pas.
            log_audit("auth.ambiguous", target=identifier[:60],
                      details=f"{len(utilisables)} comptes")
            return {"status": "error", "error": AMBIGU_ERROR}
        else:
            user = utilisables[0][0]
    else:
        user = correspondants[0][0]

    if user.is_locked():
        log_audit("auth.locked", target=user.username)
        return {"status": "error", "error": LOCKED_ERROR}

    if user.status != STATUS_ACTIVE:
        log_audit("auth.inactive", target=user.username, details=user.status)
        return {"status": "error", "error": GENERIC_ERROR}

    # --- 2. Succès : nouvelle session serveur (jeton aléatoire haché en base) ---
    session.clear()
    token = create_auth_session(user, remember=remember)
    session["csrf_token"] = secrets.token_urlsafe(32)
    log_audit(
        "auth.login",
        target=user.username,
        details=f"rôle={user.role}" + (" · session longue" if remember else ""),
        actor=user,          # le compte qui vient d'ouvrir la session
    )
    limiter.reset(ip_key)
    return {"status": "ok", "user": user, "token": token}


def sign_in_response(result: dict, remember: bool = False, requested: str | None = None):
    """Redirige vers l'espace adapté au rôle et pose le cookie de session.

    Build 1.021.0 — la connexion passe d'abord par la page de bienvenue, qui
    reçoit la destination réelle et la transmet à son bouton « Entrer ». Un
    `?next=` explicite est en revanche respecté tel quel : celui qui a suivi un
    lien profond n'a pas besoin d'un sas, il veut la page demandée.
    """
    user = result["user"]
    if user.must_change_password:
        # Mot de passe temporaire : le changement passe avant tout le reste.
        # La page de bienvenue viendra juste après, une fois le mot de passe choisi.
        target = url_for("auth.change_password")
    else:
        # Build 1.023.0 — la page de bienvenue ne reçoit plus de destination en
        # paramètre : c'est `bienvenue.continuer` qui la décide, côté serveur.
        target = safe_next_url(requested) or url_for("bienvenue.accueil")
    response = make_response(redirect(target))
    return _set_auth_cookie(response, result["token"], remember)


@bp.route("/login")
def legacy_login():
    return redirect(url_for("auth.login"), code=301)


@bp.route("/connexion", methods=["GET", "POST"])
def login():
    if g.get("user"):
        # Build 1.035.0 — on ouvre le site sur les actualités, pas le tableau de bord.
        return redirect(url_for("actualites.index"))

    error = None
    identifier = ""
    remember = False

    if request.method == "POST":
        # Bouclier : arrête une adresse qui essaie des milliers de mots de
        # passe. Le compteur par compte existait déjà ; celui par adresse
        # empêche un robot de changer de compte à chaque essai. Le seuil est
        # très haut À DESSEIN : un test du dépôt protège le droit d'entrer
        # après plusieurs fautes de frappe, et une classe partage souvent une
        # seule adresse publique.
        from .. import bouclier

        permis, attente = bouclier.autoriser_connexion()
        if not permis:
            log_audit("bouclier.connexions",
                      details=f"{bouclier.ip_reelle()} — trop d'essais")
            return render_template(
                "errors/429.html",
                message="Trop de tentatives depuis votre connexion. "
                        f"Patientez {max(1, attente // 60)} minutes.",
            ), 429

        identifier = (request.form.get("identifier") or "").strip()
        remember = (request.form.get("remember") or "").lower() in ("1", "on", "true", "yes", "oui")
        result = attempt_login(identifier, request.form.get("password") or "", remember)

        if result["status"] == "ok":
            bouclier.oublier_connexions()
            return sign_in_response(
                result, remember, request.args.get("next") or request.form.get("next")
            )
        if result["status"] == "limited":
            return render_template("errors/429.html", message=result["message"]), 429
        bouclier.noter_connexion_echouee()
        error = result.get("error")

    return render_template(
        "auth/login.html",
        error=error,
        identifier=identifier,
        remember=remember,
        notice=request.args.get("notice"),
    )


@bp.route("/deconnexion", methods=["GET", "POST"])
def logout():
    row = getattr(g, "auth_session", None)
    if row:
        revoke_session(row)
        db.session.commit()
        log_audit("auth.logout", target=row.user.username if row.user else "")
    session.clear()
    response = make_response(redirect(url_for("public.index")))
    response.delete_cookie(current_app.config.get("AUTH_COOKIE_NAME", "tic_auth"), path="/")
    return response


# ---------------------------------------------------------------------------
# Mot de passe oublié
# ---------------------------------------------------------------------------
@bp.route("/mot-de-passe-oublie", methods=["GET", "POST"])
def forgot_password():
    sent = False
    if request.method == "POST":
        identifier = (request.form.get("identifier") or "").strip()
        key = f"forgot:ip:{client_ip()}"
        limiter.hit(key, 8, 3600)

        user = _find_user(identifier)
        if user and user.status == STATUS_ACTIVE:
            open_request = PasswordResetRequest.query.filter_by(user_id=user.id, status="pending").first()
            if not open_request:
                db.session.add(PasswordResetRequest(user_id=user.id, status="pending"))
                db.session.commit()
            log_audit("auth.forgot_requested", target=user.username)

            from ..mailer import send_email
            send_email(
                user.email,
                "TIC MASTER — demande de réinitialisation de mot de passe",
                "Votre demande a été transmise à l'administration. "
                "Un administrateur vous communiquera un lien de réinitialisation.",
            )
        else:
            log_audit("auth.forgot_unknown", target=identifier[:60])

        sent = True  # même réponse dans tous les cas (anti-énumération)

    return render_template("auth/forgot.html", sent=sent)


def _token_hash(token: str) -> str:
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


@bp.route("/reinitialiser/<token>", methods=["GET", "POST"])
def reset_password(token: str):
    row = PasswordResetRequest.query.filter_by(token_hash=_token_hash(token)).first()
    valid = bool(row and row.status == "approved" and row.expires_at and row.expires_at > utcnow())
    error = None

    if request.method == "POST" and valid:
        password = request.form.get("password") or ""
        confirm = request.form.get("password_confirm") or ""
        if password != confirm:
            error = "Les deux mots de passe ne correspondent pas."
        elif not password_ok(password):
            error = "Mot de passe trop faible : " + ", ".join(password_errors(password)) + "."
        else:
            user = row.user
            user.set_password(password)
            user.must_change_password = False
            user.failed_attempts = 0
            user.locked_until = None
            row.status = "used"
            revoke_all_sessions(user)
            db.session.commit()
            log_audit("auth.password_reset", target=user.username)
            flash("Votre mot de passe a été réinitialisé. Vous pouvez vous connecter.", "success")
            return redirect(url_for("auth.login"))

    return render_template(
        "auth/reset.html", token=token, token_valid=valid, error=error
    )


# ---------------------------------------------------------------------------
# Changement de mot de passe (utilisateur connecté)
# ---------------------------------------------------------------------------
@bp.route("/changer-mot-de-passe", methods=["GET", "POST"])
@login_required
def change_password():
    error = None
    user = g.user

    if request.method == "POST":
        current = request.form.get("current_password") or ""
        new = request.form.get("new_password") or ""
        confirm = request.form.get("confirm_password") or request.form.get("new_password_confirm") or ""

        if not user.check_password(current):
            error = "Le mot de passe actuel est incorrect."
            log_audit("auth.password_change_failed", target=user.username)
        elif new != confirm:
            error = "Les deux mots de passe ne correspondent pas."
        elif current == new:
            error = "Le nouveau mot de passe doit être différent de l'ancien."
        elif not password_ok(new):
            error = "Mot de passe trop faible : " + ", ".join(password_errors(new)) + "."
        else:
            user.set_password(new)
            user.must_change_password = False
            user.failed_attempts = 0
            user.locked_until = None
            db.session.commit()
            log_audit("auth.password_changed", target=user.username)

            revoke_others = request.form.get("revoke_others") == "1"
            if revoke_others:
                try:
                    revoke_all_sessions(user, except_current=True)
                except Exception:  # pragma: no cover
                    pass
            flash("Votre mot de passe a été mis à jour.", "success")
            # Build 1.021.0 — un compte neuf (mot de passe temporaire) passe lui
            # aussi par la page de bienvenue : c'est sa toute première visite.
            return redirect(url_for("bienvenue.accueil"))

    return render_template("auth/change_password.html", error=error)
