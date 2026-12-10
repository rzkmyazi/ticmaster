# -*- coding: utf-8 -*-
"""
Configuration de TIC MASTER Aupairworld MADA
Toutes les valeurs sensibles proviennent de variables d'environnement (.env).
Aucun secret n'est codé en dur en production.
"""
import os
from datetime import timedelta
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
# `.env` : réglages généraux du poste de travail.
# `.env.local` : secrets locaux écrits par `neon env pull` / `neon deploy`.
# Jamais versionné (`.gitignore`), jamais inclus dans les archives de release.
# Sur le poste local, Neon doit l'emporter sur l'ancienne valeur restée dans
# `.env` : d'où `override=True`. En production, ce fichier n'existe pas et
# `DATABASE_URL` vient du tableau de bord de l'hébergeur.
load_dotenv(BASE_DIR / ".env")
if (BASE_DIR / ".env.local").exists():
    load_dotenv(BASE_DIR / ".env.local", override=True)


def _oracle_uri_autonome() -> str:
    """Construit l'URL Oracle à partir de variables simples.

    Oracle Cloud (Autonomous Database) fournit un « nom de connexion » du type
    `ticmaster_high`, à télécharger avec un fichier de portefeuille. Pour éviter
    d'installer ce portefeuille, on accepte aussi la forme directe :

        ORACLE_USER, ORACLE_PASSWORD, ORACLE_DSN

    avec `ORACLE_DSN = "tcps://adb.eu-frankfurt-1.oraclecloud.com:1522/xxxx_high.adb.oraclecloud.com"`.
    Le mode « mince » (thin) du pilote `python-oracledb` n'exige alors aucun
    client Oracle sur la machine — c'est ce qui rend l'hébergement possible.
    """
    dsn = os.environ.get("ORACLE_DSN", "").strip()
    utilisateur = os.environ.get("ORACLE_USER", "").strip()
    mot_de_passe = os.environ.get("ORACLE_PASSWORD", "")
    if not (dsn and utilisateur and mot_de_passe):
        return ""
    from urllib.parse import quote
    #: SQLAlchemy attend `oracle+oracledb://user:pass@dsn`. L'utilisateur et le
    #: mot de passe sont encodés ; le DSN garde ses « : » et ses « / » (ils font
    #: partie de l'adresse) et n'est donc pas encodé.
    return (f"oracle+oracledb://{quote(utilisateur, safe='')}:"
            f"{quote(mot_de_passe, safe='')}@{dsn}")


def _database_uri() -> str:
    # 1) Oracle Cloud, si les trois variables sont fournies.
    oracle = _oracle_uri_autonome()
    if oracle:
        return oracle
    url = os.environ.get("DATABASE_URL", "").strip()
    if not url:
        instance = BASE_DIR / "instance"
        instance.mkdir(parents=True, exist_ok=True)
        return f"sqlite:///{instance / 'ticmaster.db'}"
    # Render/Heroku fournissent parfois "postgres://" (non supporté par SQLAlchemy 2)
    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql://", 1)
    # Oracle via une seule variable DATABASE_URL : le pilote mince suffit.
    if url.startswith("oracle://"):
        url = url.replace("oracle://", "oracle+oracledb://", 1)
    # SQLAlchemy 2.1 utilise psycopg (v3) par défaut ; on force le pilote psycopg2,
    # seul présent dans requirements.txt (évite « No module named 'psycopg' »).
    if url.startswith("postgresql://"):
        url = "postgresql+psycopg2://" + url[len("postgresql://"):]
    return url


class Config:
    # --- Sécurité de base -------------------------------------------------
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-secret-change-me-please")
    ENV_NAME = os.environ.get("FLASK_ENV", "production")

    # --- Base de données --------------------------------------------------
    SQLALCHEMY_DATABASE_URI = _database_uri()
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # Crée automatiquement les tables manquantes au démarrage (idempotent)
    AUTO_CREATE_SCHEMA = os.environ.get("AUTO_CREATE_SCHEMA", "1") not in ("0", "false", "False")
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True}

    # --- Cookies / sessions ----------------------------------------------
    SESSION_COOKIE_NAME = "tic_session"
    AUTH_COOKIE_NAME = os.environ.get("AUTH_COOKIE_NAME", "tic_auth")
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = os.environ.get("COOKIE_SECURE", "0") == "1"
    PERMANENT_SESSION_LIFETIME = timedelta(hours=8)
    AUTH_SESSION_HOURS = int(os.environ.get("AUTH_SESSION_HOURS", "8"))
    # « Se souvenir de moi » : 30 jours, session serveur révocable
    AUTH_REMEMBER_HOURS = int(os.environ.get("AUTH_REMEMBER_HOURS", str(24 * 30)))

    # --- Anti brute-force -------------------------------------------------
    LOGIN_MAX_ATTEMPTS = int(os.environ.get("LOGIN_MAX_ATTEMPTS", "8"))
    LOGIN_LOCK_MINUTES = int(os.environ.get("LOGIN_LOCK_MINUTES", "15"))
    # Seules les connexions *échouées* comptent (une classe derrière une même
    # adresse IP doit pouvoir se connecter normalement).
    LOGIN_IP_MAX_ATTEMPTS = int(os.environ.get("LOGIN_IP_MAX_ATTEMPTS", "40"))
    LOGIN_IP_WINDOW_MINUTES = int(os.environ.get("LOGIN_IP_WINDOW_MINUTES", "10"))

    # --- Bouclier (voir app/bouclier.py) ----------------------------------
    # Réglables par l'hébergeur sans toucher au code. Valeurs tolérantes : mieux
    # vaut laisser passer un robot d'indexation que bloquer un élève.
    BOUCLIER_ACTIF = os.environ.get("BOUCLIER_ACTIF", "1") == "1"
    # 60 essais par quart d'heure : un robot en fait des milliers, une personne
    # qui se trompe dix fois reste très en dessous. Une classe partage souvent
    # une seule adresse publique — bloquer trop tôt punirait tout le monde.
    BOUCLIER_CONNEXIONS_MAX = int(os.environ.get("BOUCLIER_CONNEXIONS_MAX", "60"))
    BOUCLIER_CONNEXIONS_FENETRE = int(os.environ.get("BOUCLIER_CONNEXIONS_FENETRE", "900"))
    BOUCLIER_QUARANTAINE = int(os.environ.get("BOUCLIER_QUARANTAINE", "900"))
    BOUCLIER_BALAYAGES_MAX = int(os.environ.get("BOUCLIER_BALAYAGES_MAX", "40"))
    BOUCLIER_BALAYAGES_FENETRE = int(os.environ.get("BOUCLIER_BALAYAGES_FENETRE", "600"))

    # --- Uploads ----------------------------------------------------------
    UPLOAD_FOLDER = str(Path(os.environ.get("UPLOAD_FOLDER", BASE_DIR / "instance" / "uploads")))
    MAX_CONTENT_LENGTH = int(os.environ.get("MAX_CONTENT_MB", "30")) * 1024 * 1024
    # V3.3 build 03 : pièces jointes de la messagerie privée (10 Mo au plus ;
    # au-delà de 5 Mo, l'octet est effacé définitivement au bout d'une heure).
    MESSAGE_ATTACHMENT_MAX_MB = int(os.environ.get("MESSAGE_ATTACHMENT_MAX_MB", "10"))
    ALLOWED_UPLOAD_EXTENSIONS = {
        "png", "jpg", "jpeg", "gif", "webp", "svg",
        "pdf", "doc", "docx", "xls", "xlsx", "ppt", "pptx",
        "txt", "csv", "zip", "mp4", "webm", "mp3",
    }

    # --- Messagerie / e-mail (optionnel) ----------------------------------
    MAIL_ENABLED = os.environ.get("MAIL_ENABLED", "0") == "1"
    MAIL_SERVER = os.environ.get("MAIL_SERVER", "")
    MAIL_PORT = int(os.environ.get("MAIL_PORT", "587"))
    MAIL_USERNAME = os.environ.get("MAIL_USERNAME", "")
    MAIL_PASSWORD = os.environ.get("MAIL_PASSWORD", "")
    MAIL_FROM = os.environ.get("MAIL_FROM", "no-reply@ticmaster.local")
    MAIL_USE_TLS = os.environ.get("MAIL_USE_TLS", "1") == "1"

    # --- Divers -----------------------------------------------------------
    SITE_NAME = os.environ.get("SITE_NAME", "TIC MASTER")
    SITE_TAGLINE = os.environ.get("SITE_TAGLINE", "Plateforme de formation aux Technologies de l'Information et de la Communication")
    SUPER_ADMIN_USERNAME = os.environ.get("SUPER_ADMIN_USERNAME", "AupairworldMada")
    # Build 1.041.3 — page publique du fondateur : la signature de la plateforme,
    # sa photo de profil et sa fiche « à propos » l'ouvrent.
    LIEN_FONDATEUR = os.environ.get("LIEN_FONDATEUR",
                                   "https://www.facebook.com/aupariworldmada")
    PRESENCE_ONLINE_SECONDS = int(os.environ.get("PRESENCE_ONLINE_SECONDS", "120"))
    TIMEZONE_LABEL = os.environ.get("TIMEZONE_LABEL", "UTC")


class DevConfig(Config):
    DEBUG = True


class ProdConfig(Config):
    DEBUG = False
    SESSION_COOKIE_SECURE = os.environ.get("COOKIE_SECURE", "1") == "1"
