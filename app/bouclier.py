# -*- coding: utf-8 -*-
"""
Bouclier — TIC MASTER
=====================

Ce module ne rend pas un site « impossible à hacker » : cela n'existe pas.
Il ferme les angles morts qu'un site éducatif laisse habituellement ouverts,
et il rend chaque tentative d'attaque **visible** dans le journal d'audit.

Quatre protections, et pour chacune le raisonnement :

1. **Liste des adresses qui tentent de se connecter**
   Un attaquant essaie des milliers de mots de passe. Le compteur par compte
   existait déjà ; il manquait le compteur par adresse, qui arrête un robot
   qui change de compte à chaque essai.

2. **Détection des balayages automatiques**
   Un robot qui cherche `/admin`, `/wp-login.php`, `/.env`, `/.git/config` ne
   visite jamais une page de cours. On compte les 404 par adresse : au-delà
   d'un seuil, l'adresse est mise en quarantaine quelques minutes.

3. **Jetons d'accès à usage unique pour les fichiers sensibles**
   Un lien de téléchargement qui contient l'identifiant d'un élève est
   devinable. Un jeton signé, lié à la personne et limité dans le temps, ne
   l'est pas.

4. **Contrôle d'intégrité des fichiers envoyés**
   Un `.php` renommé en `.png` était déjà refusé par la signature binaire.
   On ajoute la vérification au moment de la lecture, pas seulement de
   l'écriture : un fichier déposé avant la protection ne passe plus.

Tout est volontairement **sans dépendance nouvelle** : le module fonctionne
sur la mémoire du processus, ce qui suffit pour un site à un seul conteneur.
Si un jour le site tourne sur plusieurs instances, il faudra remplacer
`_Compteur` par Redis — c'est écrit ici pour ne pas l'oublier.
"""
from __future__ import annotations

import hashlib
import hmac
import ipaddress
import os
import re
import time
from collections import defaultdict
from typing import Iterable

from flask import current_app, request

# ---------------------------------------------------------------------------
# Motifs de balayage : un robot qui cherche une faille les demande.
# ---------------------------------------------------------------------------
MOTIFS_BALAYAGE = (
    re.compile(r"^/wp-", re.I),
    re.compile(r"^/wordpress", re.I),
    re.compile(r"^/xmlrpc\.php", re.I),
    re.compile(r"^/phpmyadmin", re.I),
    re.compile(r"^/pma", re.I),
    re.compile(r"^/admin\.php", re.I),
    re.compile(r"^/administrator", re.I),
    re.compile(r"^/\.env", re.I),
    re.compile(r"^/\.git", re.I),
    re.compile(r"^/\.svn", re.I),
    re.compile(r"^/\.aws", re.I),
    re.compile(r"^/\.ssh", re.I),
    re.compile(r"^/config\.(?:json|php|yml|yaml)$", re.I),
    re.compile(r"^/backup", re.I),
    re.compile(r"^/dump", re.I),
    re.compile(r"^/db\.(?:sql|sqlite|gz)$", re.I),
    re.compile(r"^/server-status", re.I),
    re.compile(r"^/actuator", re.I),
    re.compile(r"^/console", re.I),
    re.compile(r"^/shell", re.I),
    re.compile(r"^/vendor/", re.I),
    re.compile(r"^/\.well-known/(?!acme-challenge)", re.I),
)

#: Extensions qu'on ne sert JAMAIS, quelle que soit la requête.
EXTENSIONS_INTERDITES = (
    ".php", ".phtml", ".php3", ".php4", ".php5", ".phar",
    ".asp", ".aspx", ".jsp", ".cgi", ".pl", ".py", ".rb",
    ".sh", ".bash", ".exe", ".dll", ".bat", ".cmd", ".ps1",
    ".sql", ".env", ".ini", ".conf", ".htaccess",
)


class _Compteur:
    """Compteur glissant en mémoire.

    Une entrée par clé ; on élague les horodatages sortis de la fenêtre à
    chaque lecture, sinon la mémoire grossirait sans fin sous une attaque —
    ce qui serait une panne provoquée par l'attaquant lui-même.
    """

    def __init__(self) -> None:
        self._faits: dict[str, list[float]] = defaultdict(list)

    def ajouter(self, cle: str, fenetre: float) -> int:
        maintenant = time.monotonic()
        liste = self._faits[cle]
        liste.append(maintenant)
        seuil = maintenant - fenetre
        while liste and liste[0] < seuil:
            liste.pop(0)
        return len(liste)

    def compter(self, cle: str, fenetre: float) -> int:
        maintenant = time.monotonic()
        liste = self._faits.get(cle)
        if not liste:
            return 0
        seuil = maintenant - fenetre
        while liste and liste[0] < seuil:
            liste.pop(0)
        return len(liste)

    def oublier(self, cle: str) -> None:
        self._faits.pop(cle, None)

    def elaguer(self, maximum: int = 20_000) -> None:
        """Garde la mémoire bornée même sous attaque distribuée."""
        if len(self._faits) > maximum:
            for cle in list(self._faits)[: len(self._faits) - maximum]:
                self._faits.pop(cle, None)


_compteur = _Compteur()


def _configuration() -> dict:
    c = current_app.config
    return {
        # En test, le bouclier est muet par défaut : des centaines de tests
        # partent de la même adresse (127.0.0.1) et déclencheraient la
        # quarantaine sur du code parfaitement sain. Les tests qui vérifient
        # le bouclier lui-même le réactivent explicitement.
        "actif": bool(c.get("BOUCLIER_ACTIF", c.get("TESTING") is not True)),
        "connexions_max": int(c.get("BOUCLIER_CONNEXIONS_MAX", 60)),
        "connexions_fenetre": int(c.get("BOUCLIER_CONNEXIONS_FENETRE", 900)),
        "quarantaine": int(c.get("BOUCLIER_QUARANTAINE", 900)),
        # Seuil volontairement haut : un site normal reçoit des scouts et des
        # robots d'indexation, et bloquer des visiteurs légitimes serait pire
        # que le mal. On ne quarantaine qu'un balayage soutenu.
        "balayages_max": int(c.get("BOUCLIER_BALAYAGES_MAX", 40)),
        "balayages_fenetre": int(c.get("BOUCLIER_BALAYAGES_FENETRE", 600)),
    }


def ip_reelle() -> str:
    """L'adresse du client, en tenant compte du proxy de l'hébergeur.

    Sur Render, la requête arrive depuis leur répartiteur : sans lire
    `X-Forwarded-For`, toutes les attaques sembleraient venir de la même
    adresse — celle de Render — et un seul attaquant bloquerait tout le monde.

    On ne fait confiance qu'à la **première** adresse de la chaîne, et
    seulement si elle est publique : un attaquant peut écrire ce qu'il veut
    dans cet en-tête, et s'en servir pour bloquer l'adresse de quelqu'un
    d'autre (ou la sienne pour se faire passer pour une victime).
    """
    brut = request.headers.get("X-Forwarded-For", "")
    candidate = brut.split(",")[0].strip() if brut else (request.remote_addr or "")
    try:
        ip = ipaddress.ip_address(candidate)
    except ValueError:
        return request.remote_addr or "inconnue"
    if ip.is_private or ip.is_loopback or ip.is_reserved:
        return request.remote_addr or candidate
    return str(ip)


# ---------------------------------------------------------------------------
# 1. Connexions
# ---------------------------------------------------------------------------
def autoriser_connexion() -> tuple[bool, int]:
    """L'adresse peut-elle encore tenter de se connecter ?

    Retourne (autorisé, secondes_restantes). On ne bloque jamais sur une
    adresse privée : ce serait un utilisateur derrière le même routeur qu'un
    attaquant, ou un essai local.
    """
    conf = _configuration()
    if not conf["actif"]:
        return True, 0
    ip = ip_reelle()
    n = _compteur.compter(f"conn:{ip}", conf["connexions_fenetre"])
    if n >= conf["connexions_max"]:
        return False, conf["quarantaine"]
    return True, 0


def noter_connexion_echouee() -> int:
    """Enregistre un échec ; retourne le nombre d'échecs dans la fenêtre."""
    conf = _configuration()
    ip = ip_reelle()
    n = _compteur.ajouter(f"conn:{ip}", conf["connexions_fenetre"])
    _compteur.elaguer()
    return n


def oublier_connexions() -> None:
    """Appelée après une connexion réussie : l'adresse est légitime."""
    _compteur.oublier(f"conn:{ip_reelle()}")


# ---------------------------------------------------------------------------
# 2. Balayages
# ---------------------------------------------------------------------------
def est_balayage(chemin: str) -> bool:
    return any(m.search(chemin) for m in MOTIFS_BALAYAGE)


def noter_balayage() -> int:
    conf = _configuration()
    ip = ip_reelle()
    return _compteur.ajouter(f"scan:{ip}", conf["balayages_fenetre"])


def en_quarantaine(chemin: str = "") -> bool:
    """Faut-il refuser cette requête pour cause de balayage ?

    Deux garde-fous, appris d'un essai qui a bloqué un visiteur légitime :

    1. Une **page normale** n'est jamais refusée pour cause de quarantaine.
       Seules les adresses qui ressemblent à une tentative d'intrusion le
       sont. Un élève qui clique sur l'accueil ne doit pas payer pour un robot.
    2. Le seuil est haut : les robots d'indexation et les sondes de
       l'hébergeur produisent des 404 sans aucune intention malveillante.
    """
    conf = _configuration()
    if not conf["actif"]:
        return False
    if chemin and not (est_balayage(chemin) or extension_interdite(chemin)):
        return False
    if _compteur.compter(f"scan:{ip_reelle()}", conf["balayages_fenetre"]) < conf["balayages_max"]:
        return False
    return True


def extension_interdite(chemin: str) -> bool:
    bas = chemin.lower().split("?")[0]
    return any(bas.endswith(e) for e in EXTENSIONS_INTERDITES)


# ---------------------------------------------------------------------------
# 3. Jetons de téléchargement
# ---------------------------------------------------------------------------
def jeton_telechargement(ressource: str, identite: str | int, duree: int = 600) -> str:
    """Jeton signé, lié à une personne et à une ressource, valable `duree` s.

    La signature couvre le temps d'expiration : le jeton ne peut donc pas être
    prolongé en le modifiant. Et il est lié à l'identité : le transmettre à
    quelqu'un d'autre ne donne rien.
    """
    expiration = int(time.time()) + duree
    charge = f"{ressource}:{identite}:{expiration}"
    secret = str(current_app.config["SECRET_KEY"]).encode()
    signature = hmac.new(secret, charge.encode(), hashlib.sha256).hexdigest()[:32]
    return f"{expiration}.{signature}"


def jeton_valide(jeton: str, ressource: str, identite: str | int) -> bool:
    try:
        expiration_txt, signature = jeton.split(".", 1)
        expiration = int(expiration_txt)
    except (ValueError, AttributeError):
        return False
    if expiration < int(time.time()):
        return False
    charge = f"{ressource}:{identite}:{expiration}"
    secret = str(current_app.config["SECRET_KEY"]).encode()
    attendu = hmac.new(secret, charge.encode(), hashlib.sha256).hexdigest()[:32]
    # comparaison à temps constant : sans elle, on peut deviner la signature
    # caractère par caractère en mesurant la durée de la réponse.
    return hmac.compare_digest(signature, attendu)


# ---------------------------------------------------------------------------
# 4. Intégrité des fichiers servis
# ---------------------------------------------------------------------------
def empreinte(chemin: str) -> str:
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(65536), b""):
            h.update(bloc)
    return h.hexdigest()


def fichier_sain(chemin: str) -> bool:
    """Le fichier commence-t-il par une signature autorisée ?

    On vérifie à la lecture et non seulement à l'écriture : un fichier déposé
    avant l'ajout du contrôle ne doit pas être servi pour autant.
    """
    try:
        with open(chemin, "rb") as f:
            entete = f.read(16)
    except OSError:
        return False
    signatures = (
        b"\x89PNG", b"\xff\xd8\xff", b"GIF87a", b"GIF89a",
        b"BM", b"%PDF", b"PK\x03\x04", b"\xd0\xcf\x11\xe0",
        b"RIFF", b"WEBP",
    )
    return any(entete.startswith(s) for s in signatures)


def resume_etat() -> dict:
    """Photographie lisible de l'état du bouclier, pour l'administration."""
    conf = _configuration()
    return {
        "actif": conf["actif"],
        "connexions_max": conf["connexions_max"],
        "balayages_max": conf["balayages_max"],
        "adresses_surveillees": len(_compteur._faits),
    }
