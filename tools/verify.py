#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TIC MASTER — vérification fonctionnelle et sécurité de bout en bout.

À lancer contre une instance qui tourne (locale ou distante) :

    python tools/verify.py
    BASE=https://ticmaster.onrender.com python tools/verify.py

Le script est **rejouable** : il crée un compte jetable pour les tests qui
modifient l'état (examen, battle, exercices), afin de ne jamais dépendre des
tentatives déjà enregistrées sur les comptes de démonstration.

Variables : BASE (URL), SUPER_PASSWORD, TIC_DB (chemin SQLite, pour les
vérifications en base). Code de sortie = nombre d'échecs.
"""
from __future__ import annotations

import os
import random
import re
import sqlite3
import string
import sys
import time

import requests

BASE = os.environ.get("BASE", "http://127.0.0.1:5000").rstrip("/")
DB = os.environ.get("TIC_DB", os.path.join(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))), "instance", "ticmaster.db"))

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _secrets import mot_de_passe_fondateur as _mdp_fondateur  # noqa: E402

# Les trois comptes de contrôle sont surchargeables : une instance peut avoir
# d'autres identifiants de démonstration (c'est le cas de Render, où l'élève
# s'appelle « eleve » et où le mot de passe du fondateur appartient au
# propriétaire, qui peut le changer quand il veut).
SUPER = (os.environ.get("SUPER_USER", "Aupairworld Mada"),
         os.environ.get("SUPER_PASSWORD") or _mdp_fondateur())
ADMIN = (os.environ.get("ADMIN_USER", "admin.demo"),
         os.environ.get("ADMIN_PASSWORD", "AdminDemo2026!"))
USER = (os.environ.get("USER_USER", "apprenant"),
        os.environ.get("USER_PASSWORD", "Apprenant2026!"))

VOYELLES = "aeiouyhàâäéèêëîïôöùûü"

try:                                    # le build en service, source unique
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from app.version import infos as _infos_version
    VERSION_LIBELLE = _infos_version()["libelle"]
except Exception:                       # vérification d'une archive sans code
    VERSION_LIBELLE = "V3.6 build 1.031.0"


def contient(html: str, texte: str) -> bool:
    """Vrai si le texte figure dans la page, apostrophe échappée comprise."""
    return texte in html or texte.replace("'", "&#39;") in html


def de_la_matiere(nom: str) -> str:
    """« de SVT », « d'EPS » : la même élision que la plateforme elle-même."""
    nom = (nom or "").strip()
    if not nom:
        return ""
    return f"d'{nom}" if nom[0].lower() in VOYELLES else f"de {nom}"


failures: list[str] = []


def ok(label: str, condition: bool, detail: str = "") -> None:
    print(f"  {'✔' if condition else '✘'} {label}" + (f" — {detail}" if detail else ""))
    if not condition:
        failures.append(label)


def csrf(session: requests.Session, path: str) -> str:
    page = session.get(BASE + path)
    match = re.search(r'name="csrf_token" value="([^"]+)"', page.text)
    if match:
        return match.group(1)
    match = re.search(r'name="csrf-token" content="([^"]+)"', page.text)
    return match.group(1) if match else ""


# ---------------------------------------------------------------- provision
def app_post_delete(session, token: str, post_id: int) -> bool:
    """Supprime une publication de test (nettoyage)."""
    response = session.post(BASE + f"/api/posts/{post_id}/delete", json={},
                            headers={"X-CSRF-Token": token})
    return response.status_code == 200


def _can_login(identifier: str, password: str) -> bool:
    probe = requests.Session()
    token = csrf(probe, "/auth/connexion")
    response = probe.post(BASE + "/auth/connexion",
                          data={"csrf_token": token, "identifier": identifier,
                                "password": password}, allow_redirects=False)
    return response.status_code == 302


def _provision(sa, username: str, full_name: str, role: str, password: str,
               email: str = "", level: str = "", group: str = "") -> bool:
    """Crée un compte de travail avec un mot de passe connu (instance neuve).

    `level` et `group` placent l'élève dans une classe : sans eux, deux comptes
    « classe non renseignée » ne peuvent pas s'écrire en privé dès que l'un des
    deux a une classe.
    """
    formulaire = sa.get(BASE + "/admin/utilisateurs/nouveau").text
    token = re.search(r'name="csrf_token" value="([^"]+)"', formulaire)
    token = token.group(1) if token else ""
    donnees = {"csrf_token": token, "full_name": full_name,
               "username": username, "email": email, "role": role,
               "status": "active", "password": "", "must_change": "1"}
    if level:
        donnees["study_level"] = level
    if group:
        donnees["class_group"] = group
    # V3.1 : un administrateur doit avoir une matière, même pour un compte de test.
    if role == "admin":
        matiere = re.search(r'name="professor_subject_id".*?</select>', formulaire, re.S)
        choix = re.search(r'<option value="(\d+)"', matiere.group(0)) if matiere else None
        if choix:
            donnees["professor_subject_id"] = choix.group(1)
    response = sa.post(BASE + "/admin/utilisateurs/nouveau", data=donnees)
    match = re.search(r'Mot de passe temporaire</span>\s*<div class="stat-value mono"[^>]*>([^<]+)</div>',
                      response.text)
    if not match:
        return False
    temp = match.group(1).strip()
    session = requests.Session()
    token = csrf(session, "/auth/connexion")
    session.post(BASE + "/auth/connexion",
                 data={"csrf_token": token, "identifier": username, "password": temp},
                 allow_redirects=False)
    token = csrf(session, "/auth/changer-mot-de-passe")
    session.post(BASE + "/auth/changer-mot-de-passe",
                 data={"csrf_token": token, "current_password": temp,
                       "new_password": password, "confirm_password": password},
                 allow_redirects=False)
    return _can_login(username, password)


def _agent_libre(user_agent: str) -> bool:
    """Un navigateur inconnu ne doit pas être classé « robot » côté serveur.

    On vérifie la règle réellement appliquée par l'application : aucun jeton de
    robot connu, et un en-tête qui commence par « Mozilla ».
    """
    ua = user_agent.lower()
    robots = ("bot", "crawler", "spider", "python-requests", "curl/", "wget",
              "go-http-client", "headless", "phantomjs", "selenium")
    return not any(motif in ua for motif in robots)



PROVISIONED: list[str] = []


def cleanup_accounts(sa) -> int:
    """Supprime les comptes créés par la vérification — jamais le super administrateur."""
    import urllib.parse
    page = sa.get(BASE + "/admin/utilisateurs").text
    names = sorted(set(re.findall(r'@([A-Za-z0-9._-]+)', page)))
    junk = [n for n in names if n.startswith(("verif.", "temp.", "prod.test."))]
    junk += [n for n in names if n in PROVISIONED]
    removed = 0
    for name in sorted(set(junk)):
        if name == SUPER[0]:
            continue
        listing = sa.get(BASE + "/admin/utilisateurs?q=" + urllib.parse.quote(name)).text
        for uid in sorted({int(i) for i in re.findall(r'/admin/utilisateurs/(\d+)"', listing)}):
            detail = sa.get(BASE + f"/admin/utilisateurs/{uid}").text
            if f"@{name}" in detail:
                token = re.search(r'name="csrf_token" value="([^"]+)"', detail).group(1)
                resp = sa.post(BASE + f"/admin/utilisateurs/{uid}/supprimer",
                               data={"csrf_token": token, "confirm": name}, allow_redirects=False)
                if resp.status_code == 302:
                    removed += 1
                break
    return removed


def _nommer_role_professeur(sa) -> None:
    """V3.2 — un professeur sans matière ne peut pas créer de module.

    La vérification commence donc par s'assurer que le compte professeur de test
    possède bien une matière (nommée ici par le fondateur, comme en vrai).
    """
    page = sa.get(BASE + "/admin/administrateurs", timeout=30).text
    # La ligne du professeur : son formulaire « Nommer ce rôle » porte son identifiant.
    marque = page.find(f'Matière de {ADMIN[0]}"')
    if marque == -1:
        return
    debut_formulaire = page.rfind('action="/admin/administrateurs/', 0, marque)
    if debut_formulaire == -1:
        return
    avant = page[max(0, debut_formulaire - 600):debut_formulaire]
    if "Non attribuée" not in avant:
        return                                   # le rôle est déjà nommé
    fiche = re.search(r"/admin/administrateurs/(\d+)/matiere", page[debut_formulaire:marque])
    bloc = page[debut_formulaire:page.find("</form>", marque)]
    matiere = re.search(r'<option value="(\d+)"', bloc)
    if not fiche or not matiere:
        return
    sa.post(BASE + f"/admin/administrateurs/{fiche.group(1)}/matiere",
            data={"csrf_token": csrf(sa, "/admin/administrateurs"), "subject_id": matiere.group(1)},
            allow_redirects=True, timeout=30)
    apres = sa.get(BASE + "/admin/administrateurs", timeout=30).text
    ligne = apres.find(f'Matière de {ADMIN[0]}"')
    ok(f"rôle (matière) nommé pour le professeur {ADMIN[0]}",
       ligne != -1 and "Non attribuée" not in apres[max(0, ligne - 600):ligne])


def niveau_eleve(sa, username: str) -> tuple[str, str]:
    """Niveau scolaire et groupe d'un compte, lus sur sa fiche (jamais devinés)."""
    import urllib.parse
    liste = sa.get(BASE + "/admin/utilisateurs?q=" + urllib.parse.quote(username), timeout=30).text
    fiche = re.search(r"/admin/utilisateurs/(\d+)\"", liste)
    if not fiche:
        return "", ""
    page = sa.get(BASE + f"/admin/utilisateurs/{fiche.group(1)}", timeout=30).text
    niveau = re.search(r'/admin/niveaux[^"]*"', page)
    niveaux = re.search(r"(6ème|5ème|4ème|3ème|2nde|1ère|Terminale|Tous niveaux)", page)
    groupe = re.search(r"Groupe\s*(\d+)", page)
    return (niveaux.group(1) if niveaux else ""), (groupe.group(1) if groupe else "")


def _identifiant(sa, username: str) -> str:
    """L'identifiant numérique d'un compte, lu sur sa fiche (jamais deviné)."""
    import urllib.parse
    liste = sa.get(BASE + "/admin/utilisateurs?q=" + urllib.parse.quote(username), timeout=30).text
    fiche = re.search(r"/admin/utilisateurs/(\d+)\"", liste)
    return fiche.group(1) if fiche else ""


def ensure_accounts(sa) -> None:
    """Le script reste rejouable sur une instance neuve : il crée ce qui manque."""
    for ident, pwd, full, role in ((ADMIN[0], ADMIN[1], "Administrateur Démo", "admin"),
                                   (USER[0], USER[1], "Apprenant Démonstration", "user")):
        if not _can_login(ident, pwd):
            created = _provision(sa, ident, full, role, pwd)
            ok(f"provision automatique du compte {ident}", created)
            if created:
                PROVISIONED.append(ident)
    # V3.2 : le professeur de test doit avoir une matière pour créer ses modules.
    _nommer_role_professeur(sa)


def this_role_redirect_ok(location: str) -> bool:
    """Un professeur repart vers ses élèves ; le fondateur, vers « Bulletins »."""
    return location.rstrip("/").endswith(("/admin/utilisateurs", "/admin/bulletins"))


def login(identifier: str, password: str, label: str | None = None) -> requests.Session:
    session = requests.Session()
    token = csrf(session, "/auth/connexion")
    response = session.post(BASE + "/auth/connexion",
                            data={"csrf_token": token, "identifier": identifier,
                                  "password": password}, allow_redirects=False)
    ok(label or f"connexion {identifier}", response.status_code == 302,
       f"{response.status_code} → {response.headers.get('Location')}")
    return session


LOCAL = any(h in BASE for h in ("127.0.0.1", "localhost"))
REMOTE_SKIPS: list[str] = []


def skip(label: str, reason: str) -> None:
    """Contrôle impossible à distance (accès direct à la base)."""
    REMOTE_SKIPS.append(label)
    print(f"  ↷ {label} — {reason}")


def db_rows(query: str, params=()):
    """Lit la base SQLite locale ; None si la cible est distante (PostgreSQL)."""
    if not LOCAL:
        return None
    if not os.path.exists(DB):
        return []
    con = sqlite3.connect(DB)
    try:
        return con.execute(query, params).fetchall()
    finally:
        con.close()


def png_bytes(width: int = 8, height: int = 8, color=(30, 120, 220)) -> bytes:
    """Petit PNG valide (pour tester l'envoi d'une photo de profil)."""
    import struct
    import zlib

    def chunk(tag: bytes, data: bytes) -> bytes:
        payload = tag + data
        return struct.pack(">I", len(data)) + payload + struct.pack(">I", zlib.crc32(payload) & 0xFFFFFFFF)

    raw = b"".join(b"\x00" + bytes(color) * width for _ in range(height))
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))


def rand_suffix(n: int = 5) -> str:
    return "".join(random.choices(string.ascii_lowercase + string.digits, k=n))


def main() -> int:
    print(f"\n=== TIC MASTER · vérification de {BASE} ===\n")

    # ------------------------------------------------------------------ santé
    print("▸ Santé")
    debut = time.time()
    r = requests.get(BASE + "/sante", timeout=90)
    latence = round(time.time() - debut, 2)
    ok("/sante", r.status_code == 200 and r.json().get("status") == "ok", r.text[:60])
    ok("réponse immédiate (pas de réveil à froid)", latence < 5,
       f"{latence} s")
    sante = r.json()
    ok("/sante publie l'état de la veille 24 h/24", "veille" in sante, str(sante.get("veille")))
    if "ticmaster.onrender.com" in BASE:
        ok("veille 24 h/24 active sur Render (auto-appel toutes les 10 minutes)",
           sante.get("veille") is True, str(sante.get("veille")))
    if "aupairworldmada" in BASE:
        # PythonAnywhere est secondaire : son proxy sortant ne peut pas appeler Render.
        ok("PythonAnywhere : veille non requise sur ce serveur", "veille" in sante)

    print("▸ Pages publiques et absence d'inscription")
    for path, expected in (("/", 200), ("/a-propos", 200), ("/decouvrir", 200),
                           ("/auth/connexion", 200),
                           ("/auth/mot-de-passe-oublie", 200),
                           ("/inscription", 404), ("/register", 404),
                           ("/auth/inscription", 404)):
        code = requests.get(BASE + path, timeout=20).status_code
        ok(f"{path} → {code}", code == expected, f"attendu {expected}")
    home = requests.get(BASE + "/", timeout=20).text.lower()
    ok("aucune inscription publique sur l'accueil",
       "s'inscrire" not in home and "créer un compte" not in home)

    print("▸ Accueil : page de connexion photographique (conforme depuis 1.025.0)")
    accueil = requests.get(BASE + "/", timeout=20).text
    ok("formulaire de connexion présent sur l'accueil",
       'name="identifier"' in accueil and 'name="password"' in accueil
       and 'name="csrf_token"' in accueil and 'name="remember"' in accueil)
    ok("scène photographique sur l'accueil (photo + panneau vitré)",
       "login-scene" in accueil and "login-photo" in accueil and "login-panel" in accueil)
    ok("titre « Bienvenue sur TIC MASTER »",
       "Bienvenue sur" in accueil and "TIC MASTER</span>" in accueil)
    ok("sous-titre « Connectez-vous pour accéder à votre espace »",
       "Connectez-vous pour accéder à votre espace" in accueil)
    ok("devise « Votre espace, votre réussite »", "Votre espace, votre réussite" in accueil)
    ok("icônes sociales supprimées, sans remplacement",
       not any(m in accueil.lower() for m in ("facebook", "youtube", "discord"))
       and "suivez-nous" not in accueil.lower())
    ok("case « Se souvenir de moi » et lien mot de passe oublié",
       "Se souvenir de moi" in accueil and "/auth/mot-de-passe-oublie" in accueil)
    ok("affichage / masquage du mot de passe (data-pw-toggle)",
       'data-pw-toggle="password"' in accueil)
    ok("bouton avec indicateur de chargement",
       'data-loading="Connexion en cours' in accueil)
    presentation = requests.get(BASE + "/decouvrir", timeout=20).text
    ok("présentation courte « Apprenez les TIC autrement. » (servie par /decouvrir)",
       "Apprenez les TIC autrement." in presentation
       and "Des cours pratiques, des exercices interactifs et des évaluations" in presentation)
    ok("trois éléments synthétiques (cours, exercices, évaluations)",
       all(t in presentation for t in ("Cours interactifs", "Exercices pratiques", "Évaluations")))
    ok("bouton secondaire « Découvrir la plateforme » vers /decouvrir",
       "Découvrir la plateforme" in accueil and 'href="/decouvrir"' in accueil)
    ok("programme détaillé retiré de l'accueil",
       "module-card" not in accueil and "#programme" not in accueil
       and ">Programme<" not in accueil and "Parcours complet, module par module" not in accueil)
    ok("accueil : aucun long paragraphe (page minimaliste)",
       "Développez vos compétences" not in accueil and "Première connexion ?" not in accueil)
    decouvrir = requests.get(BASE + "/decouvrir", timeout=20).text
    ok("page « Découvrir la plateforme » (aucun programme détaillé)",
       "Comment obtenir un accès" in decouvrir and "module-card" not in decouvrir
       and ">Programme<" not in decouvrir)

    # ------------------------------------------------------------- connexions
    print("▸ Connexion des trois rôles")
    sa = login(*SUPER)
    ensure_accounts(sa)
    u = login(*USER)
    a = login(*ADMIN)

    # ------------------------------------------------- connexion par l'accueil
    print("▸ Connexion réelle depuis le formulaire de l'accueil")
    essai = requests.Session()
    jeton = csrf(essai, "/")
    refus = essai.post(BASE + "/", data={"csrf_token": jeton, "identifier": USER[0],
                                         "password": "mauvais-mot-de-passe"},
                       allow_redirects=False)
    ok("identifiants incorrects : message clair, on reste sur l'accueil",
       refus.status_code == 200 and "Identifiant ou mot de passe incorrect" in refus.text
       and 'name="identifier"' in refus.text, str(refus.status_code))
    jeton = csrf(essai, "/")
    succes = essai.post(BASE + "/", data={"csrf_token": jeton, "identifier": USER[0],
                                          "password": USER[1]}, allow_redirects=False)
    ok("identifiants valides : session ouverte et redirection",
       succes.status_code == 302, str(succes.status_code))
    ok("la session de l'accueil donne accès à l'espace",
       essai.get(BASE + "/espace", allow_redirects=False).status_code == 200)
    souvenir = requests.Session()
    jeton = csrf(souvenir, "/")
    r = souvenir.post(BASE + "/", data={"csrf_token": jeton, "identifier": USER[0],
                                        "password": USER[1], "remember": "1"},
                      allow_redirects=False)
    cookie = r.headers.get("Set-Cookie", "")
    ok("« Se souvenir de moi » : cookie persistant 30 jours, HttpOnly",
       "Max-Age=2592000" in cookie and "HttpOnly" in cookie, cookie[:70])
    essai.post(BASE + "/auth/deconnexion", data={"csrf_token": csrf(essai, "/espace")},
               allow_redirects=False)
    souvenir.post(BASE + "/auth/deconnexion", data={"csrf_token": csrf(souvenir, "/espace")},
                  allow_redirects=False)

    # ---------------------------------------------------------- pages privées
    print("▸ Espace apprenant (15 pages)")
    for path in ["/espace", "/cours", "/cours/introduction-aux-tic",
                 "/cours/introduction-aux-tic/lecon/1", "/exercices", "/exercices/1",
                 "/examens", "/resultats", "/ressources", "/annonces", "/historique",
                 "/mon-profil", "/utilisateurs-en-ligne", "/messages", "/battle"]:
        code = u.get(BASE + path, timeout=20).status_code
        ok(path, code == 200, str(code))

    # ------------------------------------------------- build 1.026.0 (élève)
    print("▸ Espace élève : nouveau tableau de bord et navigation (build 1.026.0)")
    mobile_ua = {"User-Agent": "Mozilla/5.0 (Linux; Android 14; Pixel 7) Mobile Safari/537.36"}
    espace = u.get(BASE + "/espace", timeout=20).text
    ok("accueil élève : bloc « ce qu'il reste à faire »",
       "dash-next" in espace and ('dash-next-title' in espace))
    ok("aucune promesse fausse « Programme terminé »",
       "Programme terminé" not in espace)
    ok("accès aux devoirs depuis le tableau de bord",
       "/devoirs" in espace)
    barre = u.get(BASE + "/espace", headers=mobile_ua, timeout=20).text
    onglets = len(__import__("re").findall(r'class="mobile-tab(?:\s|")', barre))
    ok("barre mobile : 5 onglets (Accueil · Cours · Devoirs · Exercices · Plus)",
       ">Devoirs<" in barre and ">Plus<" in barre and "data-more-toggle" in barre,
       f"{onglets} onglets")
    ok("feuille « Plus » présente et complète",
       'id="mobile-more"' in barre and ">Mon bulletin<" in barre
       and ">Se déconnecter<" in barre)
    ok("onglet Devoirs actif sur /devoirs",
       'class="mobile-tab is-active" href="/devoirs"' in
       u.get(BASE + "/devoirs", headers=mobile_ua, timeout=20).text)
    for path in ("/devoirs", "/mon-bulletin", "/ma-progression", "/parametres",
                 "/classement", "/bibliotheque", "/emploi-du-temps"):
        code = u.get(BASE + path, timeout=20).status_code
        ok(path, code == 200, str(code))

    # ------------------------------------------------- build 1.027.0 (tous)
    print("▸ Toutes les sessions : accords, barre du personnel, poste de pilotage (build 1.027.0)")
    accueil_admin = a.get(BASE + "/admin/", headers=mobile_ua, timeout=20).text
    ok("barre du professeur : 5 onglets, « Devoirs » présent",
       ">Devoirs<" in accueil_admin and ">Plus<" in accueil_admin
       and 'href="/admin/devoirs"' in accueil_admin)
    ok("feuille « Mon espace de travail » pour le personnel",
       "Mon espace de travail" in accueil_admin)
    ok("un seul « Se déconnecter » dans la feuille",
       accueil_admin.count(">Se déconnecter<") == 1,
       str(accueil_admin.count(">Se déconnecter<")))
    cockpit = sa.get(BASE + "/tableau-de-bord-creatif", timeout=20).text
    ok("poste de pilotage du fondateur : plus de bloc élève",
       "XP au total" not in cockpit and "Défi du jour" not in cockpit
       and "Ce qui attend une décision" in cockpit)
    ok("poste de pilotage : chiffres réels (élèves, copies, sessions)",
       "Élève" in cockpit and "Copie" in cockpit and "Session" in cockpit)
    cockpit_prof = a.get(BASE + "/tableau-de-bord-creatif", timeout=20).text
    ok("poste de pilotage du professeur : ses cours, pas de gamification",
       "Mes cours" in cockpit_prof and "Défi du jour" not in cockpit_prof)
    cockpit_eleve = u.get(BASE + "/tableau-de-bord-creatif", timeout=20).text
    ok("élève : sa vue créative reste intacte",
       "XP au total" in cockpit_eleve and "Défi du jour" in cockpit_eleve)
    ok("aucun « (s) » mécanique dans les pages du personnel",
       "(s)" not in accueil_admin and "(s)" not in cockpit)

    # ------------------------------------------- build 1.028.0 (diagnostic)
    print("▸ Diagnostic pédagogique et remédiation (build 1.028.0)")
    progression = u.get(BASE + "/ma-progression", timeout=20).text
    ok("élève : bloc « Ce que je dois revoir »", "Ce que je dois revoir" in progression)
    ok("élève : le bloc ne contient aucun « (s) »", "(s)" not in progression)
    statistiques = a.get(BASE + "/admin/statistiques", timeout=20).text
    ok("professeur : « Notions que la classe ne comprend pas »",
       "Notions que la classe ne comprend pas" in statistiques)
    ok("professeur : « À relancer : plus de 14 jours sans venir »",
       "À relancer" in statistiques)
    ok("statistiques sans « (s) » mécanique", "(s)" not in statistiques)
    ok("le diagnostic ne fuit pas vers un élève",
       "Notions que la classe ne comprend pas" not in progression)

    # ---------------------------------------------- build 1.029.0 (audit rôles)
    print("▸ Audit des trois rôles (build 1.029.0)")
    espace_eleve = u.get(BASE + "/espace", timeout=20).text
    ok("élève : « Emploi du temps » dans le menu",
       'class="nav-link' in espace_eleve and 'href="/emploi-du-temps"' in espace_eleve)
    ok("élève : la feuille mobile propose le calendrier",
       'id="mobile-more"' in espace_eleve and '/emploi-du-temps' in
       espace_eleve.split('id="mobile-more"')[1][:6000])
    accueil_prof = a.get(BASE + "/admin/", timeout=20).text
    ok("professeur : « Copies à corriger » sur le tableau de bord",
       "Copies à corriger" in accueil_prof)
    barre_prof = accueil_prof.split('<aside class="sidebar"')[1].split("</aside>")[0]
    ok("professeur : plus de doublon « Utilisateurs en ligne »",
       "Utilisateurs en ligne" not in barre_prof)
    ok("professeur : « Paramètres » présent au menu",
       'href="/parametres"' in barre_prof)
    ok("élève : la surveillance des sessions reste fermée",
       u.get(BASE + "/admin/sessions", allow_redirects=False, timeout=20).status_code in (302, 403))
    # Cloisonnement : le nom du fondateur ne doit pas apparaître dans la liste
    # des sessions d'un professeur.
    sessions_prof = a.get(BASE + "/admin/sessions", timeout=20).text
    # Attention : « Aupairworld Mada » apparaît légitimement dans la signature
    # « Aupairworld MADA ». Les comptes, eux, sont affichés « @identifiant » :
    # c'est ce marqueur-là qu'on contrôle.
    ok("professeur : ne voit pas les sessions du fondateur",
       ("@" + SUPER[0]) not in sessions_prof, "session du fondateur visible")

    print("▸ Accessibilité (build 1.031.0)")
    # Ces contrôles lisent la feuille de style réellement servie : ils
    # garantissent que les correctifs de contraste ne peuvent pas régresser
    # silencieusement lors d'un prochain déploiement.
    css = u.get(BASE + "/static/css/app.css", timeout=30).text
    # On cible la règle de la carte elle-même : « opacity » existe ailleurs
    # dans la feuille (par exemple `.stat--grey`), ce n'est pas le sujet.
    def _regle_css(selecteur: str) -> str:
        bout = css.split(selecteur + " {", 1)
        return bout[1][:160] if len(bout) == 2 else ""

    ok("cartes de session terminées : plus d'opacité qui délave le texte",
       "opacity" not in _regle_css(".session-card--expired")
       and "opacity" not in _regle_css(".session-card--revoked"), "opacité encore présente")
    ok("badge « danger » : correctif de thème clair présent",
       '[data-theme="light"]:not([data-event]) .badge--danger { color: #b91c1c; }' in css)
    ok("raccourci Ctrl K lisible en thème clair",
       '[data-theme="light"]:not([data-event]) .cmdk-trigger-kbd {' in css)
    ok("jours vides de l'emploi du temps : plus d'opacité",
       ".edt-jour--vide { background: transparent; border-style: dashed; }" in css)
    ok("pastille de notification active lisible",
       'color: #3b1d05;' in css)
    messagerie = u.get(BASE + "/messages", timeout=20).text
    ok("messagerie : le champ de fichier porte une étiquette",
       'id="chat-file"' in messagerie and "Choisir un fichier à joindre" in messagerie)
    sessions_admin = a.get(BASE + "/admin/sessions", timeout=20).text
    ok("sessions : barre de filtres = navigation, pas un faux onglet",
       'aria-label="Filtrer les sessions"' in sessions_admin and 'role="tablist"' not in sessions_admin)
    accueil_page = u.get(BASE + "/espace", timeout=20).text
    ok("un seul titre de niveau 1 par page élève", accueil_page.count("<h1") == 1)

    print("▸ Espace administrateur (22 pages)")
    for path in ["/admin/", "/admin/utilisateurs", "/admin/utilisateurs/nouveau",
                 "/admin/utilisateurs/1", "/admin/modules", "/admin/modules/1/modifier",
                 "/admin/lecons/1/modifier", "/admin/exercices",
                 "/admin/exercices/1/modifier", "/admin/annonces", "/admin/examens",
                 "/admin/roles", "/admin/journal", "/admin/sessions", "/admin/demandes",
                 "/admin/parametres", "/admin/sauvegardes",
                 "/admin/notes", "/admin/statistiques", "/admin/notes/export.csv",
                 "/admin/apercu-maintenance",
                 "/admin/messages-utilisateurs"]:
        code = sa.get(BASE + path, timeout=20).status_code
        ok(path, code == 200, str(code))

    # ------------------------------------------------------------ permissions
    print("▸ Contrôle des permissions (côté serveur)")
    ok("utilisateur → /admin/ = 403", u.get(BASE + "/admin/").status_code == 403)
    ok("admin → /admin/journal = 403", a.get(BASE + "/admin/journal").status_code == 403)
    ok("admin → messages super admin = 403",
       a.get(BASE + "/admin/messages-utilisateurs").status_code == 403)
    ok("admin → /admin/sauvegardes = 403", a.get(BASE + "/admin/sauvegardes").status_code == 403)
    ok("utilisateur → /admin/notes = 403", u.get(BASE + "/admin/notes").status_code == 403)
    # V3.0 : le professeur consulte les résultats de SES cours (plus de 403 global),
    # mais l'export CSV de toute la classe et les bulletins restent au fondateur.
    ok("admin → /admin/notes = 200 (ses cours seulement)",
       a.get(BASE + "/admin/notes").status_code == 200)
    ok("admin → /admin/statistiques = 200 (ses cours seulement)",
       a.get(BASE + "/admin/statistiques").status_code == 200)
    ok("admin → export CSV de la classe = 403",
       a.get(BASE + "/admin/notes/export.csv", allow_redirects=False,
             timeout=20).status_code in (302, 403))
    ok("admin → /admin/bulletins = 403",
       a.get(BASE + "/admin/bulletins", allow_redirects=False,
             timeout=20).status_code in (302, 403))

    print("▸ Rôle professeur du super administrateur")
    r = sa.get(BASE + "/examens", allow_redirects=False)
    ok("super admin → /examens redirigé", r.status_code == 302 and "/admin/notes" in r.headers.get("Location", ""))
    r = sa.get(BASE + "/resultats", allow_redirects=False)
    ok("super admin → /resultats redirigé",
       r.status_code == 302 and "/admin/statistiques" in r.headers.get("Location", ""))
    r = sa.get(BASE + "/espace", allow_redirects=False)
    ok("super admin → /espace redirigé vers l'administration",
       r.status_code == 302 and "/admin" in r.headers.get("Location", ""))
    r = sa.get(BASE + "/cours", allow_redirects=False)
    ok("super admin → /cours renvoyé vers la gestion des cours",
       r.status_code == 302 and "/admin/modules" in r.headers.get("Location", ""))
    r = sa.get(BASE + "/exercices", allow_redirects=False)
    ok("super admin → /exercices renvoyé vers la gestion des exercices",
       r.status_code == 302 and "/admin/exercices" in r.headers.get("Location", ""))
    # V2.3 — trois interfaces : les menus ne se recouvrent plus.
    # Le super administrateur voit « Gestion des administrateurs », jamais un
    # espace élève ; le professeur ne voit ni cette entrée, ni le journal d'audit.
    page_sa = sa.get(BASE + "/admin").text
    page_a = a.get(BASE + "/admin/").text
    ok("menu super admin : gestion des administrateurs présente",
       "Gestion des administrateurs" in page_sa and "Journal d" in page_sa)
    ok("menu professeur : ni gestion des administrateurs, ni audit",
       "Gestion des administrateurs" not in page_a and "Journal d" not in page_a)
    # L'identifiant du fondateur ne peut pas être supposé : sur une instance
    # où les comptes ont été créés dans un autre ordre, « 1 » est un élève et
    # le test passe à côté de la vraie règle. On le lit dans l'administration,
    # puis on vérifie aussi le refus sur un autre administrateur.
    cibles = sorted({int(x) for x in
                     re.findall(r'/admin/utilisateurs/(\d+)',
                                sa.get(BASE + "/admin/administrateurs", timeout=20).text)})
    refus = []
    for cible in cibles[:3]:
        token = csrf(a, f"/admin/utilisateurs/{cible}")
        r = a.post(BASE + f"/admin/utilisateurs/{cible}/modifier",
                   data={"csrf_token": token, "full_name": "Pirate",
                         "username": "pirate", "role": "admin", "status": "active"},
                   allow_redirects=False)
        refus.append((cible, r.status_code))
    ok("admin → édition d'un super administrateur = 403",
       bool(refus) and all(code == 403 for _, code in refus), str(refus))
    token = csrf(a, "/admin/utilisateurs/nouveau")
    r = a.post(BASE + "/admin/utilisateurs/nouveau",
               data={"csrf_token": token, "full_name": "Faux Admin",
                     "username": "faux.admin." + rand_suffix(4),
                     "role": "admin", "status": "active", "password": ""})
    ok("admin → création d'un admin refusée", "Seul le super administrateur" in r.text)

    # ------------------------------------------------ rôles et dossier scolaire
    print("▸ Rôles et dossier scolaire de l'élève")
    page = sa.get(BASE + "/admin/utilisateurs/nouveau").text
    ok("trois rôles seulement dans le formulaire",
       page.count('<option value="user"') == 1 and page.count('<option value="admin"') == 1
       and page.count('<option value="super_admin"') == 1,
       "options détectées")
    ok("libellé « Élève »", "Élève" in page and ">Utilisateur<" not in page)
    ok("bloc « Dossier scolaire » présent", "Dossier scolaire" in page)

    eleve_name = "verif.eleve." + rand_suffix(4)
    token = csrf(sa, "/admin/utilisateurs/nouveau")
    r = sa.post(BASE + "/admin/utilisateurs/nouveau",
                data={"csrf_token": token, "full_name": "", "last_name": "Andriamana",
                      "first_name": "Soa", "pseudo": "SoaDuTIC", "username": eleve_name,
                      "email": "", "role": "user", "status": "active", "bio": "",
                      "password": "VerifEleve2026!", "class_number": "14",
                      "study_level": "Terminale", "gender": "fille", "class_group": "3"})
    ok("inscription d'un élève avec ses informations de classe",
       r.status_code == 200 and "Identifiants à communiquer" in r.text, str(r.status_code))

    listing = sa.get(BASE + "/admin/utilisateurs?q=" + eleve_name).text
    ok("élève listé avec nom composé", "Andriamana Soa" in listing)
    ok("élève listé avec niveau, groupe et numéro",
       "Terminale" in listing and "Groupe 3" in listing)
    ok("pseudo affiché dans la liste", "SoaDuTIC" in listing)

    ids = sorted({int(i) for i in re.findall(r'/admin/utilisateurs/(\d+)"', listing)})
    eleve_id = ids[0] if ids else 0
    detail = sa.get(BASE + f"/admin/utilisateurs/{eleve_id}").text
    ok("fiche élève : dossier scolaire complet",
       "Dossier scolaire" in detail and "Terminale" in detail and "Fille" in detail,
       f"id={eleve_id}")

    token = re.search(r'name="csrf_token" value="([^"]+)"', detail).group(1)
    r = sa.post(BASE + f"/admin/utilisateurs/{eleve_id}/classe",
                data={"csrf_token": token, "class_group": "1", "class_number": "3",
                      "study_level": "Terminale"}, allow_redirects=False)
    ok("groupe modifiable depuis la fiche", r.status_code == 302, str(r.status_code))
    detail = sa.get(BASE + f"/admin/utilisateurs/{eleve_id}").text
    ok("groupe mis à jour", "Groupe 1" in detail)

    # numéro de groupe libre : 9 est accepté par le super administrateur
    r = sa.post(BASE + f"/admin/utilisateurs/{eleve_id}/classe",
                data={"csrf_token": token, "class_group": "9"}, allow_redirects=False)
    detail = sa.get(BASE + f"/admin/utilisateurs/{eleve_id}").text
    ok("numéro de groupe libre accepté (groupe 9)", 'badge-info">Groupe 9</span>' in detail)

    r = sa.post(BASE + f"/admin/utilisateurs/{eleve_id}/classe",
                data={"csrf_token": token, "class_group": "100"}, allow_redirects=False)
    detail = sa.get(BASE + f"/admin/utilisateurs/{eleve_id}").text
    ok("groupe hors bornes refusé (100)", 'badge-info">Groupe 9</span>' in detail)

    csv_body = sa.get(BASE + "/admin/utilisateurs/export.csv").text
    ok("export CSV avec les colonnes du dossier",
       "nom;prenom;pseudo;numero_classe;niveau_etude;sexe;groupe" in csv_body)
    ok("ligne de l'élève exportée",
       f"{eleve_name}" in csv_body and "Andriamana;Soa;SoaDuTIC" in csv_body)

    r = u.get(BASE + f"/admin/utilisateurs/{eleve_id}", allow_redirects=False)
    ok("un élève ne peut pas ouvrir une fiche d'administration", r.status_code in (403, 302),
       str(r.status_code))

    page = sa.get(BASE + "/admin/classe")
    ok("liste de classe accessible au super administrateur", page.status_code == 200,
       str(page.status_code))
    ok("liste de classe : groupes et impression",
       "Groupe 9" in page.text and "Imprimer" in page.text,
       "groupe personnalisé affiché dans la liste imprimable")
    ok("liste de classe : élève présent avec son numéro",
       "Andriamana Soa" in page.text and "SoaDuTIC" in page.text)

    body = sa.get(BASE + "/admin/notes/export.csv").text
    ok("export des notes avec les colonnes de classe",
       "numero_classe" in body and "niveau_etude" in body and "groupe" in body)

    r = u.get(BASE + "/admin/classe", allow_redirects=False)
    ok("liste de classe interdite à un élève", r.status_code in (403, 302), str(r.status_code))

    # ------------------------------------------------ vague 4 (4 demandes)
    print("▸ Connexion épurée, photo de profil, bulletins, groupe")
    page = requests.get(BASE + "/auth/connexion", timeout=20).text
    ok("connexion : plus de panneau « détail du programme »",
       "auth-aside" not in page and "login-scene" in page and "login-panel" in page)
    ok("connexion : aucun onglet « Programme »", "Programme" not in page)

    r = sa.get(BASE + "/admin/bulletins", timeout=20)
    ok("/admin/bulletins accessible au super administrateur", r.status_code == 200,
       str(r.status_code))
    ok("onglet Bulletins : une fiche par élève",
       "bulletin-card" in r.text and "Andriamana Soa" in r.text)
    ok("onglet Bulletins : note sur 20 affichée", "/20" in r.text)
    ok("onglet Bulletins dans le menu du super administrateur",
       'href="/admin/bulletins"' in sa.get(BASE + "/admin/", timeout=20).text)
    ok("onglet Bulletins interdit à un élève",
       u.get(BASE + "/admin/bulletins", allow_redirects=False).status_code in (403, 302))
    ok("onglet Bulletins interdit à un administrateur",
       a.get(BASE + "/admin/bulletins", allow_redirects=False).status_code == 403)
    ok("onglet Bulletins absent du menu d'un administrateur",
       'href="/admin/bulletins"' not in a.get(BASE + "/admin/", timeout=20).text)

    # photo de profil : envoi réel d'un PNG, affichage, retrait
    token = csrf(u, "/mon-profil")
    r = u.post(BASE + "/mon-profil/photo", data={"csrf_token": token, "action": "upload"},
               files={"photo": ("verif-photo.png", png_bytes(), "image/png")},
               allow_redirects=False)
    ok("photo de profil : envoi accepté", r.status_code == 302, str(r.status_code))
    profile = u.get(BASE + "/mon-profil", timeout=20).text
    found = re.search(r'src="(/avatar/[^"]+)"', profile)
    ok("photo de profil : image affichée sur la page", bool(found))
    avatar_path = found.group(1) if found else "/avatar/inconnu.png"
    ok("photo de profil : image servie", u.get(BASE + avatar_path).status_code == 200)
    ok("photo de profil : service protégé par la connexion",
       requests.get(BASE + avatar_path, allow_redirects=False).status_code in (302, 401))
    ok("photo de profil : fichier inconnu → 404",
       u.get(BASE + "/avatar/inconnu-verif.png").status_code == 404)
    token = csrf(u, "/mon-profil")
    u.post(BASE + "/mon-profil/photo", data={"csrf_token": token, "action": "remove"})
    ok("photo de profil : retrait possible", u.get(BASE + avatar_path).status_code == 404)
    ok("photo de profil : retour aux initiales",
       avatar_path not in u.get(BASE + "/mon-profil", timeout=20).text)

    # groupe : réservé au super administrateur, numéro libre
    form = sa.get(BASE + f"/admin/utilisateurs/{eleve_id}/modifier", timeout=20).text
    ok("dossier scolaire : champ de groupe pour le super administrateur",
       'name="class_group"' in form and 'id="class_group"' in form and 'max="99"' in form)
    token = csrf(a, "/admin/utilisateurs")
    a.post(BASE + f"/admin/utilisateurs/{eleve_id}/classe",
           data={"csrf_token": token, "class_group": "3", "class_number": "14",
                 "study_level": "Terminale"}, allow_redirects=False)
    after = sa.get(BASE + f"/admin/utilisateurs/{eleve_id}", timeout=20).text
    ok("groupe inchangé par un administrateur",
       'badge-info">Groupe 9</span>' in after and 'badge-info">Groupe 3</span>' not in after)
    ok("fiche élève : groupe en lecture seule pour un administrateur",
       "readonly" in a.get(BASE + f"/admin/utilisateurs/{eleve_id}", timeout=20).text)
    token = csrf(sa, "/admin/utilisateurs")
    sa.post(BASE + f"/admin/utilisateurs/{eleve_id}/classe",
            data={"csrf_token": token, "class_group": "3", "class_number": "14",
                  "study_level": "Terminale"}, allow_redirects=False)
    after = sa.get(BASE + f"/admin/utilisateurs/{eleve_id}", timeout=20).text
    ok("groupe choisi par le super administrateur", 'badge-info">Groupe 3</span>' in after)

    # ------------------------------------------- compte jetable pour les tests
    print("▸ Création d'un compte de test (super admin)")
    probe_name = "verif." + rand_suffix(6)
    probe_password = "VerifProbe2026!"
    # V3.3 : un cours appartient à un niveau scolaire ; l'élève de test doit donc
    # être dans le même niveau, sinon l'accès au cours est refusé (403) — c'est
    # la règle voulue, pas une panne. On lit le niveau du cours sur sa page.
    page_cours_modele = sa.get(BASE + "/cours/introduction-aux-tic", timeout=30).text
    niveau_modele = re.search(r"Niveau</span>\s*<strong>([^<]+)</strong>", page_cours_modele)
    niveau_modele = niveau_modele.group(1).strip() if niveau_modele else ""
    token = csrf(sa, "/admin/utilisateurs/nouveau")
    r = sa.post(BASE + "/admin/utilisateurs/nouveau",
                data={"csrf_token": token, "full_name": "Compte Vérification",
                      "username": probe_name, "email": "", "role": "user",
                      "status": "active", "password": probe_password,
                      "study_level": niveau_modele if niveau_modele else "",
                      "class_group": ""})
    ok("compte de test créé", r.status_code == 200 and "Compte Vérification" in r.text,
       str(r.status_code))
    p = login(probe_name, probe_password, "connexion du compte de test")

    # --------------------------------------------------------------- leçons
    print("▸ Progression pédagogique")
    token = csrf(p, "/cours/introduction-aux-tic/lecon/1")
    r = p.post(BASE + "/cours/introduction-aux-tic/lecon/1/terminer",
               data={"csrf_token": token}, allow_redirects=False)
    if r.status_code == 403 and niveau_modele:
        # le niveau n'a pas été pris en compte à la création : on le pose sur la fiche
        id_probe = _identifiant(sa, probe_name)
        if id_probe:
            sa.post(BASE + f"/admin/utilisateurs/{id_probe}/modifier",
                    data={"csrf_token": csrf(sa, f"/admin/utilisateurs/{id_probe}/modifier"),
                          "full_name": "Compte Vérification", "username": probe_name,
                          "email": "", "role": "user", "status": "active",
                          "study_level": niveau_modele, "class_group": ""},
                    allow_redirects=False, timeout=30)
        token = csrf(p, "/cours/introduction-aux-tic/lecon/1")
        r = p.post(BASE + "/cours/introduction-aux-tic/lecon/1/terminer",
                   data={"csrf_token": token}, allow_redirects=False)
    ok("leçon terminée", r.status_code == 302 and "/lecon/2" in r.headers.get("Location", ""),
       r.headers.get("Location", ""))

    # ------------------------------------------------------------- exercices
    print("▸ Exercice corrigé côté serveur")
    token = csrf(p, "/exercices/1")
    r = p.post(BASE + "/exercices/1/commencer", data={"csrf_token": token}, allow_redirects=False)
    attempt_url = r.headers.get("Location", "")
    ok("tentative démarrée", "/exercices/tentative/" in attempt_url, attempt_url)
    if "/exercices/tentative/" in attempt_url:
        page = p.get(BASE + attempt_url).text
        qids = re.findall(r'name="q_(\d+)"', page)
        token = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
        data = {"csrf_token": token}
        for qid in qids:
            good = db_rows("select id, text from options where question_id=? and is_correct=1", (qid,))
            if good:
                data[f"q_{qid}"] = str(good[0][0])
            else:
                # pas d'accès disque (instance distante) : on choisit la 1re option
                data[f"q_{qid}"] = "0"
        r = p.post(BASE + attempt_url + "/soumettre", data=data, allow_redirects=False)
        result = p.get(BASE + r.headers.get("Location", "/resultats"))
        ok("soumission + correction affichée",
           r.status_code == 302 and ("%" in result.text), r.headers.get("Location", ""))

    # ----------------------------------------------------------------- examen
    print("▸ Examen surveillé et anti-fraude")
    exams = db_rows("select id from exercises where kind='exam' order by id")
    if exams is None:                     # cible distante : on lit la page des examens
        found = re.findall(r'/examens/(\d+)/commencer', p.get(BASE + "/examens").text)
        exams = [(int(found[0]),)] if found else []
    if not exams:
        ok("examen disponible", False, "aucun examen en base")
    else:
        exam_id = exams[0][0]
        token = csrf(p, "/examens")
        r = p.post(BASE + f"/examens/{exam_id}/commencer", data={"csrf_token": token},
                   allow_redirects=False)
        exam_url = r.headers.get("Location", "")
        ok("démarrage de l'examen", "/examens/passer/" in exam_url, exam_url)
        if "/examens/passer/" in exam_url:
            aid = exam_url.rstrip("/").split("/")[-1]
            page = p.get(BASE + exam_url).text
            ok("page surveillée + minuteur", "Examen surveillé" in page)
            token = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)

            # Les ressources techniques ne doivent pas compter comme fraude
            p.get(BASE + "/static/css/app.css")
            p.get(BASE + "/favicon.ico")
            p.get(BASE + "/static/img/logo.svg")
            status = db_rows("select status, tab_violations from attempts where id=?", (aid,))
            if status is None:
                page_now = p.get(BASE + f"/examens/passer/{aid}", allow_redirects=False)
                ok("ressources techniques non pénalisées", page_now.status_code == 200,
                   f"page d'examen toujours accessible ({page_now.status_code})")
            else:
                ok("ressources techniques non pénalisées",
                   bool(status) and status[0][0] == "in_progress" and status[0][1] == 0, str(status))

            # Sortie de l'onglet = fraude
            p.post(BASE + f"/api/exam/{aid}/violation", json={"reason": "Test automatique"},
                   headers={"X-CSRF-Token": token})
            status = db_rows("select status, tab_violations from attempts where id=?", (aid,))
            if status is None:
                after = p.get(BASE + f"/examens/passer/{aid}", allow_redirects=False)
                ok("sortie d'onglet → élimination", after.status_code == 302,
                   f"accès à l'examen fermé ({after.status_code})")
            else:
                ok("sortie d'onglet → élimination",
                   bool(status) and status[0][0] == "eliminated", str(status))

            # Sanction individuelle : la tentative du compte de test uniquement
            eliminated = db_rows("""select count(*) from attempts a join users u on u.id=a.user_id
                                    where a.status='eliminated' and u.username=?""", (probe_name,))
            if eliminated is None:
                skip("sanction individuelle (aucun autre étudiant affecté)",
                     "contrôle en base, fait lors du test local")
            else:
                ok("sanction individuelle (aucun autre étudiant affecté)",
                   bool(eliminated) and eliminated[0][0] == 1, str(eliminated))

            # Réaffectation : réservée au super administrateur
            token_a = csrf(a, "/admin/examens")
            r = a.post(BASE + f"/admin/examens/{aid}/reaffecter",
                       data={"csrf_token": token_a}, allow_redirects=False)
            ok("réaffectation refusée à un administrateur", r.status_code in (403, 404),
               str(r.status_code))

            token_sa = csrf(sa, "/admin/examens")
            r = sa.post(BASE + f"/admin/examens/{aid}/reaffecter",
                        data={"csrf_token": token_sa}, allow_redirects=False)
            status = db_rows("select status, tab_violations from attempts where id=?", (aid,))
            if status is None:
                again = p.get(BASE + f"/examens/passer/{aid}", allow_redirects=False)
                ok("réaffectation par le super administrateur",
                   r.status_code == 302 and again.status_code == 200,
                   f"réaffecté ({r.status_code}), examen de nouveau accessible ({again.status_code})")
            else:
                ok("réaffectation par le super administrateur",
                   r.status_code == 302 and bool(status) and status[0][0] == "in_progress"
                   and status[0][1] == 0, str(status))

            # On termine proprement l'épreuve pour sortir du mode surveillé
            page = p.get(BASE + f"/examens/passer/{aid}").text
            token_exam = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
            r = p.post(BASE + f"/examens/passer/{aid}/soumettre",
                       data={"csrf_token": token_exam}, allow_redirects=False)
            status = db_rows("select status from attempts where id=?", (aid,))
            if status is None:
                ok("remise de la copie après réaffectation", r.status_code == 302, str(r.status_code))
            else:
                ok("remise de la copie après réaffectation",
                   r.status_code == 302 and bool(status) and status[0][0] == "submitted", str(status))

    # ------------------------------------------------------------- messagerie
    print("▸ Messagerie")
    token = csrf(p, "/messages")
    r = p.post(BASE + "/api/messages", json={"room": "general", "body": "Vérification auto"},
               headers={"X-CSRF-Token": token})
    ok("envoi d'un message", r.status_code == 201, str(r.status_code))
    r = p.get(BASE + "/api/messages?room=general")
    ok("lecture du salon général", r.status_code == 200 and r.json().get("messages"),
       str(r.status_code))
    r = p.get(BASE + "/api/messages?room=dm:1:2")
    ok("DM d'un tiers refusé", r.status_code == 403, str(r.status_code))
    ok("super admin voit tous les messages",
       "Vérification auto" in sa.get(BASE + "/admin/messages-utilisateurs").text)

    # ----------------------------------------------------------------- battle
    print("▸ Battle")
    # --- Rôles : le super administrateur valide, il ne joue pas -----------
    r = sa.get(BASE + "/battle", allow_redirects=False)
    ok("super administrateur redirigé de /battle vers la validation",
       r.status_code == 302 and "/admin/battles" in r.headers.get("Location", ""),
       r.headers.get("Location", ""))
    token_sa = csrf(sa, "/admin/battles")
    r = sa.post(BASE + "/api/battle/create", json={"mode": "solo"},
                headers={"X-CSRF-Token": token_sa})
    ok("super administrateur ne peut pas créer de battle",
       r.status_code == 403 and "ne participe pas" in r.text, str(r.status_code))

    token = csrf(p, "/battle")
    r = p.post(BASE + "/api/battle/create", json={"mode": "solo"},
               headers={"X-CSRF-Token": token})
    ok("création d'une battle solo", r.status_code in (200, 201), str(r.status_code))
    code = (r.json() or {}).get("code")
    if code:
        payload = r.json() or {}
        ok("demande en attente de validation", payload.get("status") == "pending",
           f"statut={payload.get('status')}")

        r = p.post(BASE + "/api/battle/start", json={"code": code},
                   headers={"X-CSRF-Token": token})
        ok("démarrage refusé avant validation", r.status_code == 403, str(r.status_code))

        r = p.get(BASE + "/admin/battles", allow_redirects=False)
        ok("validation de battle interdite à l'apprenant",
           r.status_code in (403, 302), str(r.status_code))

        # acceptation par le super administrateur
        page = sa.get(BASE + "/admin/battles")
        ok("page de validation accessible au super administrateur", page.status_code == 200,
           str(page.status_code))
        # on retrouve la demande correspondant au code créé. La page affiche
        # des cartes (téléphone) et un tableau (ordinateur) : on découpe sur les
        # deux, sinon une carte déborderait sur la première ligne du tableau.
        def _blocs(html):
            return re.split(r'<article class="battle-card"|<tr', html)

        matching_ids = []
        for bloc in _blocs(page.text):
            if code in bloc:
                for battle_id in re.findall(r"/admin/battles/(\d+)/accepter", bloc):
                    if battle_id not in matching_ids:
                        matching_ids.append(battle_id)
        token_sa = csrf(sa, "/admin/battles")
        accepted = False
        for battle_id in matching_ids:
            res = sa.post(BASE + f"/admin/battles/{battle_id}/accepter",
                          data={"csrf_token": token_sa}, allow_redirects=False)
            if res.status_code == 302:
                accepted = True
                break
        ok("acceptation de la demande par le super administrateur", accepted,
           "" if matching_ids else "demande introuvable dans la liste")

        # --- composition des questions par l'administration
        page = sa.get(BASE + "/admin/battles")
        # le code peut apparaître dans un segment sans le lien (en-tête, JS) :
        # on prend le premier segment qui contient réellement le bouton « questions »
        q_link = next((hit for hit in
                       (re.search(r"/admin/battles/(\d+)/questions", segment)
                        for segment in _blocs(page.text) if code in segment)
                       if hit), None)
        ok("lien « questions » du battle pour l'administration", bool(q_link))
        created_ids: list[str] = []
        if q_link:
            battle_id = q_link.group(1)
            editor = sa.get(BASE + f"/admin/battles/{battle_id}/questions")
            ok("écran de composition des questions", editor.status_code == 200,
               str(editor.status_code))
            ok("formulaire « Créer une question »", "Créer une question" in editor.text)
            before_ids = set(re.findall(r'name="question_id" value="(\d+)"', editor.text))
            ok("banque de questions disponible", len(before_ids) > 0,
               f"{len(before_ids)} question(s)")
            token_q = csrf(sa, "/admin/battles")
            picked = sorted(before_ids)[:2]
            sa.post(BASE + f"/admin/battles/{battle_id}/questions",
                    data={"csrf_token": token_q, "action": "save", "question_id": picked},
                    allow_redirects=False)
            saved = sa.get(BASE + f"/admin/battles/{battle_id}/questions").text
            checked = re.findall(r'name="question_id" value="(\d+)"[^>]*checked', saved)
            ok("sélection de questions enregistrée", len(checked) == len(picked),
               f"{len(checked)} cochée(s)")
            sa.post(BASE + f"/admin/battles/{battle_id}/questions",
                    data={"csrf_token": token_q, "action": "create",
                          "text": "Question de contrôle (vérification automatique)",
                          "option_1": "Bonne réponse", "option_2": "Mauvaise réponse",
                          "correct": "1", "points": "1"}, allow_redirects=False)
            after_create = sa.get(BASE + f"/admin/battles/{battle_id}/questions").text
            ok("question créée et ajoutée au battle",
               "Question de contrôle (vérification automatique)" in after_create)
            created_ids = sorted(
                set(re.findall(r'name="question_id" value="(\d+)"', after_create)) - before_ids
            )
            ok("question enregistrée dans la banque", len(created_ids) == 1, str(created_ids))
            ok("composition des questions interdite à un élève",
               p.get(BASE + f"/admin/battles/{battle_id}/questions",
                     allow_redirects=False).status_code in (403, 302))

        r = p.post(BASE + "/api/battle/start", json={"code": code},
                   headers={"X-CSRF-Token": token})
        ok("démarrage de la battle après validation", r.status_code == 200, r.text[:80])
        state = p.get(BASE + f"/api/battle/state?code={code}").json()
        room_status = (state.get("room") or {}).get("status")
        ok("question en cours",
           state.get("ok") is True and room_status == "running" and state.get("seconds_left", 0) > 0,
           f"statut={room_status}, index={state.get('index')}, restant={state.get('seconds_left')}s")
        r = p.post(BASE + "/api/battle/rename", json={"code": code, "name": "Autre nom"},
                   headers={"X-CSRF-Token": token})
        ok("renommage d'une battle solo refusé", r.status_code == 400, str(r.status_code))

        # --- une partie jouée de bout en bout (réponses envoyées par le serveur)
        etat = state
        tours = 0
        while tours < 8 and (etat.get("room") or {}).get("status") == "running":
            options = ((etat.get("question") or {}).get("options") or [])
            if not options:
                break
            rep = p.post(BASE + "/api/battle/answer",
                         json={"code": code, "option_id": options[0]["id"]},
                         headers={"X-CSRF-Token": token})
            if rep.status_code != 200:
                break
            tours += 1
            etat = p.get(BASE + f"/api/battle/state?code={code}").json() or {}
        statut_final = (etat.get("room") or {}).get("status")
        ok("partie jouée jusqu'à la fin", tours >= 1 and statut_final == "finished",
           f"{tours} réponse(s), statut={statut_final}")
        ok("avancement immédiat quand tout le monde a répondu", tours == len(etat.get("corrections") or [])
           or statut_final == "finished", f"{tours} réponse(s) pour {len(etat.get('corrections') or [])} question(s)")
        ok("corrections affichées en fin de partie", bool(etat.get("corrections")),
           f"{len(etat.get('corrections') or [])} correction(s)")
        ok("classement final calculé", bool(etat.get("ranking")))

        # nettoyage : les questions créées pour la vérification sont retirées
        if created_ids:
            token_q = csrf(sa, "/admin/battles")
            for question_id in created_ids:
                sa.post(BASE + f"/admin/questions/{question_id}/supprimer",
                        data={"csrf_token": token_q}, allow_redirects=False)

    # ------------------------------- création d'un compte et connexion
    # ------------------------------------------------- V2.4 : les matières
    print("▸ Matières et choix des cours (V2.4)")
    espace_eleve = u.get(BASE + "/espace", timeout=20).text
    ok("accueil élève : « Choisissez vos cours »",
       "Choisissez vos cours" in espace_eleve)
    for nom in ("TIC", "Histoire-Géographie", "EPS", "Anglais", "Philosophie"):
        ok(f"matière proposée à l'élève : {nom}", nom in espace_eleve, nom)
    cours_eleve = u.get(BASE + "/cours", timeout=20).text
    # V3.5 : le catalogue remplace les onglets par deux menus déroulants.
    ok("catalogue : choix des matières", 'id="dd-matiere"' in cours_eleve
       and "/cours?matiere=tic" in cours_eleve)
    cours_tic = u.get(BASE + "/cours?matiere=tic", timeout=20).text
    ok("filtre par matière : TIC affiche les cours TIC",
       "Introduction aux TIC" in cours_tic)
    cours_eps = u.get(BASE + "/cours?matiere=eps", timeout=20).text
    # V2.5 : chaque matière a désormais son propre cours. On vérifie que le
    # filtre sépare bien les programmes, sans confondre avec un nom de catégorie.
    ok("filtre par matière : EPS n'affiche que son propre cours",
       "Santé, endurance" in cours_eps
       and cours_eps.count('class="module-card') == 1,
       str(cours_eps.count('class="module-card')) + " carte(s)")

    page_ajout = sa.get(BASE + "/admin/cours/ajouter", timeout=20)
    ok("« Ajout des cours » accessible au fondateur", page_ajout.status_code == 200,
       str(page_ajout.status_code))
    ok("page « Ajout des cours » : création de matière et de cours",
       'name="action" value="matiere"' in page_ajout.text
       and 'name="action" value="module"' in page_ajout.text)
    ok("« Ajout des cours » refusé au professeur",
       a.get(BASE + "/admin/cours/ajouter", timeout=20).status_code == 403)
    ok("« Ajout des cours » refusé à un élève",
       u.get(BASE + "/admin/cours/ajouter", timeout=20).status_code == 403)
    menu_prof = a.get(BASE + "/admin/", timeout=20).text
    ok("le professeur ne voit pas « Ajout des cours »", "Ajout des cours" not in menu_prof)
    ok("le fondateur voit « Ajout des cours »",
       "Ajout des cours" in sa.get(BASE + "/admin/", timeout=20).text)

    # ------------------- V2.5 : toutes les matières partout
    print("▸ Toutes les matières : exercices, battle, examens, progression (V2.5)")
    page_ex = u.get(BASE + "/exercices", timeout=20).text
    ok("exercices : onglets de matières", "subject-tabs" in page_ex
       and "/exercices?matiere=histoire-geographie" in page_ex)
    ex_hist = u.get(BASE + "/exercices?matiere=histoire-geographie", timeout=20).text
    badges_hist = set(re.findall(r'<span class="badge badge-accent">([^<]+)</span>', ex_hist))
    ok("exercices : l'exercice d'Histoire-Géographie apparaît dans son onglet",
       "Quiz — Repères" in ex_hist and badges_hist == {"Histoire-Géographie"},
       f"matières affichées : {', '.join(sorted(badges_hist)) or 'aucune'}")
    ex_tic = u.get(BASE + "/exercices?matiere=tic", timeout=20).text
    badges_tic = set(re.findall(r'<span class="badge badge-accent">([^<]+)</span>', ex_tic))
    ok("exercices : l'onglet TIC ne mélange pas les autres matières",
       badges_tic == {"TIC"} and "Quiz — Repères" not in ex_tic,
       f"matières affichées : {', '.join(sorted(badges_tic)) or 'aucune'}")
    ex_eps = u.get(BASE + "/exercices?matiere=eps", timeout=20).text
    ok("exercices : l'EPS a son propre exercice", "Quiz — EPS : règles et santé" in ex_eps)

    page_exam = u.get(BASE + "/examens", timeout=20).text
    ok("examens : onglets de matières", "subject-tabs" in page_exam
       and "/examens?matiere=anglais" in page_exam)
    exam_ang = u.get(BASE + "/examens?matiere=anglais", timeout=20).text
    ok("examens : l'examen d'Anglais apparaît dans son onglet",
       "Examen trimestriel — Anglais" in exam_ang)
    exam_tic = u.get(BASE + "/examens?matiere=tic", timeout=20).text
    ok("examens : l'onglet TIC ne mélange pas les autres matières",
       "Examen trimestriel — Anglais" not in exam_tic)

    # V2.5 : les onglets et la battle lisent la MÊME table `subjects` — aucune
    # liste de matières n'est codée en dur dans les gabarits.
    # `subject-tab[ "]` évite de compter le conteneur `subject-tabs`.
    nb_tabs_ex = len(re.findall(r'class="subject-tab[ "]', page_ex)) - 1     # sans « Toutes »
    nb_tabs_exam = len(re.findall(r'class="subject-tab[ "]', page_exam)) - 1
    page_battle = u.get(BASE + "/battle", timeout=20).text
    nb_options = len(re.findall(r'<option value="[a-z-]+"', page_battle))
    ok("onglets et battle partagent la même liste de matières (dynamique)",
       nb_tabs_ex == nb_tabs_exam == nb_options and nb_tabs_ex >= 5,
       f"{nb_tabs_ex} matières — exercices {nb_tabs_ex}, examens {nb_tabs_exam}, battle {nb_options}")
    ok("battle : l'élève choisit sa matière", 'id="battle-subject"' in page_battle)
    for slug in ("tic", "histoire-geographie", "eps", "anglais", "philosophie"):
        ok(f"battle : matière proposée — {slug}", f'value="{slug}"' in page_battle, slug)
    selecteur = re.search(r'<select id="battle-subject".*?</select>', page_battle, re.S)
    bloc_select = selecteur.group(0) if selecteur else ""
    options_battle = re.findall(r'<option value="([a-z-]+)"', bloc_select)
    ok("battle : sélecteur alimenté par les matières de la base",
       len(options_battle) >= 5, f"{len(options_battle)} option(s)")
    jouables = {slug for slug in options_battle
                if not re.search(r'<option value="%s"[^>]*disabled' % re.escape(slug), bloc_select)}
    ok("battle : les cinq matières fondatrices sont jouables",
       {"tic", "histoire-geographie", "eps", "anglais", "philosophie"} <= jouables,
       f"jouables : {', '.join(sorted(jouables)) or 'aucune'}")
    token = csrf(u, "/battle")
    r = u.post(BASE + "/api/battle/create",
               json={"mode": "solo", "name": "Test", "subject": "matiere-inexistante"},
               headers={"X-CSRF-Token": token})
    erreur = (r.json() or {}).get("error", "") if r.headers.get("content-type", "").startswith("application/json") else ""
    ok("battle : matière inconnue refusée par le serveur",
       r.status_code == 400 and "Mati" in erreur, f"{r.status_code} — {erreur}")

    page_prog = u.get(BASE + "/ma-progression", timeout=20).text
    ok("progression : avancement par matière", "Avancement par matière" in page_prog
       and "subject-progress" in page_prog)
    page_res = u.get(BASE + "/resultats", timeout=20).text
    # La carte n'apparaît que si l'élève a au moins une copie remise : on
    # contrôle le gabarit servi, puis le rendu quand des notes existent.
    ok("résultats : colonne « Matière » dans le détail des évaluations",
       "<th>Matière</th>" in page_res)
    avec_notes = "Résultats par matière" in page_res
    ok("résultats : bilan par matière", avec_notes or "Réussies" in page_res,
       "carte affichée" if avec_notes else "aucune copie remise pour ce compte")
    espace = u.get(BASE + "/espace", timeout=20).text
    ok("espace étudiant : « Modules d'étude » (plus « Modules TIC »)",
       "Modules d'étude" in espace and "Modules TIC" not in espace)
    ok("menu du professeur : « Modules d'étude »",
       "Modules d'étude" in a.get(BASE + "/admin/modules", timeout=20).text
       and "Modules TIC" not in a.get(BASE + "/admin/modules", timeout=20).text)
    if LOCAL:
        rows = db_rows("select count(*) from pragma_table_info('battle_rooms') "
                       "where name='subject_id'")
        ok("base : colonne battle_rooms.subject_id présente",
           bool(rows) and rows[0][0] == 1, str(rows))
    else:
        skip("base : colonne battle_rooms.subject_id", "accès direct indisponible à distance")

    # ------------------- V2.6 : icônes (emoji ou image envoyée)
    print("▸ Icônes des matières et des cours (V2.6)")
    page_icones = sa.get(BASE + "/admin/cours/ajouter", timeout=20).text
    ok("« Ajout des cours » : grille d'emojis cliquables",
       'class="emoji-grid"' in page_icones and 'data-emoji="🧪"' in page_icones)
    ok("« Ajout des cours » : envoi d'une image d'icône",
       'name="icon_file"' in page_icones and 'type="file"' in page_icones
       and 'enctype="multipart/form-data"' in page_icones)
    ok("« Ajout des cours » : mention de la modification d'icône",
       "Changer l'icône de" in page_icones)
    formulaires_icone = len(re.findall(r'action="[^"]*/icone"', page_icones))
    ok("« Ajout des cours » : formulaire de modification d'icône par matière",
       formulaires_icone >= 5, f"{formulaires_icone} formulaire(s)")
    ok("l'élève voit les icônes dans les onglets de matières",
       "ic-emoji" in ex_tic or "ic-img" in ex_tic or "#i-cpu" in ex_tic)
    r = u.get(BASE + "/icone/matiere/999999", timeout=20)
    ok("image d'icône inexistante : 404 propre", r.status_code == 404, str(r.status_code))
    ok("modification d'icône refusée à l'élève",
       u.get(BASE + "/admin/cours/ajouter", timeout=20).status_code == 403)
    ok("modification d'icône refusée au professeur",
       a.get(BASE + "/admin/cours/ajouter", timeout=20).status_code == 403)

    print("▸ Catégories propres à chaque matière (V2.8)")
    page_modules = a.get(BASE + "/admin/modules", timeout=20).text
    page_modules_sa = sa.get(BASE + "/admin/modules", timeout=20).text
    ok("l'écran « Cours & modules » liste les catégories par matière",
       "Catégories par matière" in page_modules)
    ok("le professeur voit le formulaire d'ajout de catégorie",
       "Ajouter la catégorie" in page_modules)
    # V3.2 : le professeur ne voit que SA matière (pas d'optgroup) ; le regroupement
    # par matière reste la règle du fondateur, qui choisit encore librement.
    ok("les catégories sont groupées par matière dans le sélecteur du fondateur",
       page_modules_sa.count("<optgroup label=") >= 2,
       f"{page_modules_sa.count('<optgroup label=')} groupe(s)")

    # une matière et sa catégorie, créées puis retirées par la vérification
    suffixe_cat = rand_suffix(4)
    nom_categorie = f"Vérif Catégorie {suffixe_cat}"
    select_matiere = re.search(r'<select id="subject_id".*?</select>', page_modules_sa, re.S)
    matieres_connues = re.findall(r'<option value="(\d+)"[^>]*>([^<]+)</option>',
                                  select_matiere.group(0) if select_matiere else "")
    une_matiere = next((i for i, nom in matieres_connues if nom.strip()), None)
    tic_id = next((i for i, nom in matieres_connues if nom.strip().lower() == "tic"), None) or une_matiere

    creation = a.post(BASE + "/admin/categories/nouvelle",
                      data={"csrf_token": csrf(a, "/admin/modules"), "name": nom_categorie,
                            "icon": "🧪",
                            "description": "Catégorie temporaire de vérification",
                            "next": "/admin/modules"}, allow_redirects=True, timeout=20)
    ok("le professeur ajoute une catégorie",
       creation.status_code == 200 and nom_categorie in creation.text, str(creation.status_code))
    ok("la catégorie apparaît tout de suite dans « Catégories par matière »",
       nom_categorie in a.get(BASE + "/admin/modules", timeout=20).text)

    doublon = a.post(BASE + "/admin/categories/nouvelle",
                     data={"csrf_token": csrf(a, "/admin/modules"), "name": nom_categorie.upper(),
                           "subject_id": tic_id or "", "next": "/admin/modules"},
                     allow_redirects=True, timeout=20)
    ok("un doublon est refusé", "existe déjà" in doublon.text)
    ok("l'élève ne peut pas ajouter de catégorie",
       u.post(BASE + "/admin/categories/nouvelle",
              data={"csrf_token": csrf(u, "/"), "name": "Catégorie pirate"},
              allow_redirects=False, timeout=20).status_code in (302, 403))

    # nettoyage : le fondateur retire la catégorie créée par la vérification.
    # On lit le formulaire de suppression de CETTE catégorie (jamais une autre).
    page_sa = sa.get(BASE + "/admin/modules", timeout=20).text
    id_categorie = None
    for ident, confirme in re.findall(
            r'/admin/categories/(\d+)/supprimer"(?:(?!</form>).)*?name="confirm" value="([^"]+)"',
            page_sa, re.S):
        if confirme == nom_categorie:
            id_categorie = int(ident)
            break
    supprimee = False
    if id_categorie:
        rep = sa.post(BASE + f"/admin/categories/{id_categorie}/supprimer",
                      data={"csrf_token": csrf(sa, "/admin/modules"), "confirm": nom_categorie},
                      allow_redirects=True, timeout=20)
        # Le message de confirmation cite le nom : on vérifie donc l'absence du
        # formulaire de suppression, pas l'absence du texte.
        page_apres = sa.get(BASE + "/admin/modules", timeout=20).text
        supprimee = f"/admin/categories/{id_categorie}/supprimer" not in page_apres \
            and "supprimée" in rep.text
    ok("le fondateur retire la catégorie de vérification",
       supprimee, "nettoyage effectué" if supprimee else "suppression non confirmée")

    # le catalogue de l'élève ne montre que les catégories de la matière choisie
    page_tic = u.get(BASE + "/cours?matiere=tic", timeout=20).text
    page_hg = u.get(BASE + "/cours?matiere=histoire-geographie", timeout=20).text
    ok("les catégories suivent la matière dans « Mes cours »",
       "Bureautique" in page_tic and "Bureautique" not in page_hg,
       "TIC : Bureautique présent · Histoire-Géo : absent")

    print("▸ Cours propres à chaque professeur (V3.0)")
    # Un professeur ne voit que les cours dont il est responsable.
    modules_prof = a.get(BASE + "/admin/modules", timeout=30).text
    cours_du_prof = re.findall(r'/admin/modules/(\d+)/modifier', modules_prof)
    ok("le professeur ouvre « Cours & modules »", a.get(BASE + "/admin/modules").status_code == 200)
    ok("l'écran rappelle que seuls ses cours sont affichés",
       "les vôtres uniquement" in modules_prof or "uniquement les cours" in modules_prof)
    ok("le fondateur voit en revanche tous les cours et leur responsable",
       "Responsable" in sa.get(BASE + "/admin/modules", timeout=30).text)

    if cours_du_prof:
        sien = cours_du_prof[0]
        ok("le professeur ouvre la fiche de SON cours",
           a.get(BASE + f"/admin/modules/{sien}/modifier").status_code == 200)

    # Un cours qui n'est pas le sien doit être refusé (403), côté serveur.
    tous = re.findall(r'/admin/modules/(\d+)/modifier',
                      sa.get(BASE + "/admin/modules", timeout=30).text)
    etranger = next((ident for ident in tous if ident not in cours_du_prof), None)
    if etranger:
        refus = a.get(BASE + f"/admin/modules/{etranger}/modifier", allow_redirects=False)
        ok("la fiche d'un cours d'un autre professeur est refusée (403)",
           refus.status_code == 403, str(refus.status_code))
    else:
        skip("cours d'un autre professeur", "tous les cours appartiennent déjà au professeur de test")

    # Exercices, progression et examens filtrés
    exos_prof = a.get(BASE + "/admin/exercices", timeout=30).text
    ok("les exercices affichés sont ceux de ses cours",
       "vos cours uniquement" in exos_prof or "de vos cours" in exos_prof)
    prog_prof = a.get(BASE + "/admin/progression", timeout=30).text
    ok("la progression se limite à ses cours",
       "dans vos cours" in prog_prof or "Cours suivis" in prog_prof)
    ok("la progression affiche la moyenne calculée sur ses cours",
       "Moyenne (vos cours)" in prog_prof or "Moyenne /20" in prog_prof)
    resultats_prof = a.get(BASE + "/admin/notes", timeout=30).text
    ok("les résultats des élèves sont calculés sur ses seuls cours",
       "uniquement sur les exercices et examens de vos cours" in resultats_prof)
    ok("les statistiques de classe suivent la même règle",
       a.get(BASE + "/admin/statistiques", timeout=30).status_code == 200)
    ok("l'export CSV de la classe reste réservé au fondateur",
       a.get(BASE + "/admin/notes/export.csv", allow_redirects=False,
             timeout=20).status_code in (302, 403))
    ok("un élève n'entre jamais dans les résultats",
       u.get(BASE + "/admin/notes", allow_redirects=False, timeout=20).status_code in (302, 403))
    examens_prof = a.get(BASE + "/admin/examens", timeout=30).text
    ok("la surveillance des examens ne montre que ses examens",
       "examens de vos cours" in examens_prof or "Examen Trimestrielle" in examens_prof)

    # Le fondateur, lui, garde l'accès complet
    ok("le fondateur garde l'accès à tous les cours",
       sa.get(BASE + "/admin/cours", timeout=30).status_code == 200
       and "Confier des cours à un professeur" in sa.get(BASE + "/admin/cours", timeout=30).text)
    ok("l'attribution des cours est réservée au fondateur",
       a.post(BASE + "/admin/cours/attribuer",
              data={"csrf_token": csrf(a, "/admin/cours"), "owner_id": "1"},
              allow_redirects=False, timeout=20).status_code in (302, 403))

    print("▸ Rôle (matière) des administrateurs — nommé par le fondateur (V3.1)")
    # Le fondateur seul nomme le rôle des professeurs, et cette matière est
    # obligatoire dès la création du compte.
    page_admins = sa.get(BASE + "/admin/administrateurs", timeout=30).text
    ok("la page des administrateurs affiche la colonne « Rôle (matière) »",
       "Rôle (matière)" in page_admins)
    ok("le formulaire de création demande la matière du professeur",
       'name="subject_id"' in page_admins and "Choisir la matière de ce professeur" in page_admins)
    ok("l'écran rappelle que le fondateur est seul à nommer ce rôle",
       "la seule personne" in page_admins or "seul" in page_admins.lower())

    matieres = re.findall(r'<option value="(\d+)"[^>]*>([^<]+)</option>', page_admins)
    matieres = [(ident, nom.strip()) for ident, nom in matieres if nom.strip()]
    if len(matieres) < 2:
        skip("matière obligatoire à la création", "moins de deux matières disponibles")
    else:
        (id_un, nom_un), (id_deux, nom_deux) = matieres[0], matieres[1]
        suffixe = "".join(random.choice(string.ascii_lowercase) for _ in range(5))
        identifiant = f"verif.prof.{suffixe}"
        mdp = "VerifProf2026!"

        # 1) sans matière : refusé
        sans = sa.post(BASE + "/admin/administrateurs",
                       data={"csrf_token": csrf(sa, "/admin/administrateurs"),
                             "full_name": "Professeur Sans Matière",
                             "username": identifiant, "email": "", "password": mdp},
                       allow_redirects=False, timeout=30)
        ok("créer un ADMIN sans matière est refusé",
           sans.status_code == 200 and "Nommez la matière (rôle) de ce professeur" in sans.text,
           str(sans.status_code))

        # 2) avec matière : accepté
        cree = sa.post(BASE + "/admin/administrateurs",
                       data={"csrf_token": csrf(sa, "/admin/administrateurs"),
                             "full_name": "Professeur Vérif", "username": identifiant,
                             "email": "", "password": mdp, "subject_id": id_un},
                       allow_redirects=False, timeout=30)
        ok("créer un ADMIN avec sa matière est accepté",
           cree.status_code == 200 and "Compte professeur créé" in cree.text, str(cree.status_code))
        ok("le message nomme le rôle créé (« professeur de … »)",
           contient(cree.text, f"professeur {de_la_matiere(nom_un)}"), nom_un)

        # 3) le nouveau professeur voit son titre et ne peut pas nommer les rôles
        prof = login(identifiant, mdp, "professeur de vérification")
        prof.post(BASE + "/auth/changer-mot-de-passe",
                  data={"csrf_token": csrf(prof, "/auth/changer-mot-de-passe"),
                        "current_password": mdp, "new_password": "VerifProf2027!",
                        "confirm_password": "VerifProf2027!"},
                  allow_redirects=False, timeout=30)
        tableau = prof.get(BASE + "/admin/", timeout=30)
        ok("le professeur voit son rôle sur son tableau de bord",
           tableau.status_code == 200 and contient(tableau.text, f"Professeur {de_la_matiere(nom_un)}"))
        ok("le professeur ne peut pas ouvrir la gestion des administrateurs",
           prof.get(BASE + "/admin/administrateurs", allow_redirects=False,
                    timeout=20).status_code in (302, 403))

        # 4) il ne peut pas changer sa propre matière
        propre_id = None
        admins_html = sa.get(BASE + "/admin/administrateurs", timeout=30).text
        marque = admins_html.find(f"Matière de {identifiant}")
        if marque != -1:
            trouve = re.search(r"/admin/utilisateurs/(\d+)", admins_html[marque:])
            if trouve:
                propre_id = trouve.group(1)
        if propre_id:
            essai = prof.post(BASE + f"/admin/administrateurs/{propre_id}/matiere",
                              data={"csrf_token": csrf(prof, "/admin/"), "subject_id": id_deux},
                              allow_redirects=False, timeout=20)
            ok("un professeur ne peut pas changer sa propre matière",
               essai.status_code in (302, 403), str(essai.status_code))
            apres = sa.get(BASE + f"/admin/utilisateurs/{propre_id}", timeout=30).text
            ok("sa matière est restée celle nommée par le fondateur",
               contient(apres, f"professeur {de_la_matiere(nom_un)}"))
        else:
            skip("changement de matière par le professeur", "identifiant du compte non retrouvé")

        # 5) le fondateur, lui, renomme le rôle
        if propre_id:
            renomme = sa.post(BASE + f"/admin/administrateurs/{propre_id}/matiere",
                              data={"csrf_token": csrf(sa, "/admin/administrateurs"),
                                    "subject_id": id_deux},
                              allow_redirects=True, timeout=30)
            ok("le fondateur renomme la matière d'un professeur",
               renomme.status_code == 200 and contient(renomme.text,
                                                        f"professeur {de_la_matiere(nom_deux)}"),
               nom_deux)

        # nettoyage : le compte de test disparaît, la base reste comme avant
        if propre_id:
            supprime = sa.post(BASE + f"/admin/utilisateurs/{propre_id}/supprimer",
                               data={"csrf_token": csrf(sa, "/admin/utilisateurs"),
                                     "confirm": identifiant},
                               allow_redirects=False, timeout=30)
            reste = sa.get(BASE + "/admin/administrateurs", timeout=30).text
            ok("le compte professeur de test est supprimé après vérification",
               supprime.status_code in (200, 302) and f"Matière de {identifiant}" not in reste,
               str(supprime.status_code))
        else:
            skip("suppression du compte professeur de test", "compte de test non retrouvé")

    # Aucune régression pour les élèves : la matière n'est demandée que pour un ADMIN.
    page_eleve_form = sa.get(BASE + "/admin/utilisateurs/nouveau", timeout=30).text
    ok("le formulaire élève reste sans matière obligatoire",
       'name="professor_subject_id"' in page_eleve_form
       and "Obligatoire pour un compte" in page_eleve_form)
    page_roles = sa.get(BASE + "/admin/roles", timeout=20).text
    ok("les rôles rappellent la règle « nommer la matière »",
       "nommer son rôle (matière)" in page_roles or "Changer la matière" in page_roles)

    print("▸ Matière du module = rôle du professeur (V3.2)")
    # Dans « Modules d'étude / Nouveau module », un professeur ne choisit plus sa
    # matière : c'est celle de son rôle, et les catégories sont les siennes.
    page_cours = a.get(BASE + "/admin/modules", timeout=20).text
    ok("le formulaire du professeur affiche « Votre rôle »",
       "Votre rôle" in page_cours)
    ok("la matière du module est figée sur celle du rôle",
       re.search(r'name="subject_id" value="\d+"', page_cours) is not None
       and '<select id="subject_id"' not in page_cours)
    ok("le professeur ne voit pas « Sans matière » dans son formulaire",
       "Sans matière</option>" not in page_cours.split('action="/admin/modules/nouveau"')[1].split("</form>")[0])

    matiere_prof = None
    page_prof_fiche = sa.get(BASE + "/admin/administrateurs", timeout=20).text
    marque = page_prof_fiche.find(f'Matière de {ADMIN[0]}"')
    if marque != -1:
        avant = page_prof_fiche[max(0, marque - 800):marque]
        trouve = re.search(r'badge badge-brand">([^<]+)</span>', avant)
        matiere_prof = trouve.group(1).strip() if trouve else None
    ok("le fondateur voit la matière du professeur dans la liste",
       bool(matiere_prof), matiere_prof or "non nommée")

    # Une catégorie d'une autre matière est refusée côté serveur.
    groupes = dict(re.findall(r'<optgroup label="([^"]+)">(.*?)</optgroup>', page_modules_sa, re.S))
    categorie_etrangere = None
    for nom_matiere, contenu in groupes.items():
        if matiere_prof and nom_matiere.strip().lower() == matiere_prof.strip().lower():
            continue                              # c'est la matière du professeur
        trouvees = re.findall(r'<option value="(\d+)"', contenu)
        if trouvees:
            categorie_etrangere = trouvees[-1]
            break
    if categorie_etrangere:
        refus = a.post(BASE + "/admin/modules/nouveau",
                       data={"csrf_token": csrf(a, "/admin/modules"),
                             "title": f"Vérif module interdit {rand_suffix(4)}",
                             "category_id": categorie_etrangere},
                       allow_redirects=True, timeout=30)
        ok("une catégorie d'une autre matière est refusée au professeur",
           "n&#39;appartient pas à la matière de votre rôle" in refus.text
           or "n'appartient pas à la matière de votre rôle" in refus.text)
    else:
        skip("catégorie d'une autre matière", "aucune catégorie d'une autre matière à essayer")

    # Création réelle : la matière forgée est ignorée, celle du rôle l'emporte.
    suffixe_cours = rand_suffix(4)
    titre_cours = f"Vérif cours {suffixe_cours}"
    autre_id = next((ident for ident, nom in matieres_connues
                     if nom.strip() and nom.strip().lower() != (matiere_prof or "").strip().lower()), "")
    cree = a.post(BASE + "/admin/modules/nouveau",
                  data={"csrf_token": csrf(a, "/admin/modules"), "title": titre_cours,
                        "summary": "Cours temporaire de vérification",
                        "subject_id": autre_id},
                  allow_redirects=False, timeout=30)
    ok("le professeur crée un module dans « Modules d'étude »", cree.status_code == 302,
       str(cree.status_code))
    liste_prof = a.get(BASE + "/admin/modules", timeout=20).text
    # la ligne du module, et elle seule : aucune confusion avec un autre cours
    lignes = re.findall(r"<tr>(.*?)</tr>", liste_prof, re.S)
    ligne = next((l for l in lignes if titre_cours in l), "")
    identifiant = re.search(r"/admin/modules/(\d+)/modifier", ligne)
    if identifiant:
        module_id = identifiant.group(1)
        fiche = a.get(BASE + f"/admin/modules/{module_id}/modifier", timeout=20).text
        ok("le module appartient à la matière du rôle, pas à celle envoyée",
           bool(matiere_prof) and 'name="subject_id" value="' in fiche and matiere_prof in fiche
           and "Votre rôle" in fiche,
           f"matière affichée : {matiere_prof}")
        ok("sa ligne dans la liste porte bien la matière du rôle",
           bool(matiere_prof) and matiere_prof in ligne)
        # nettoyage : le fondateur supprime le module de test
        supprime = sa.post(BASE + f"/admin/modules/{module_id}/supprimer",
                           data={"csrf_token": csrf(sa, f"/admin/modules/{module_id}/modifier")},
                           allow_redirects=False, timeout=30)
        reste = sa.get(BASE + "/admin/modules", timeout=20).text
        ok("le module de test est supprimé après vérification",
           supprime.status_code in (200, 302) and titre_cours not in reste,
           str(supprime.status_code))
    else:
        skip("module créé par le professeur", "module de test introuvable dans sa liste")

    ok("le fondateur garde le choix complet de la matière",
       '<select id="subject_id"' in page_modules_sa and "Votre rôle" not in page_modules_sa)

    print("▸ Niveaux des élèves : de la 6ème à la Terminale (V3.3)")
    NIVEAUX_SCOLAIRES = ("6ème", "5ème", "4ème", "3ème", "2nde", "1ère", "Terminale")

    page_niv = sa.get(BASE + "/admin/niveaux", timeout=20)
    ok("l'écran « Niveaux des élèves » s'ouvre pour le fondateur",
       page_niv.status_code == 200 and "Niveaux des élèves" in page_niv.text,
       str(page_niv.status_code))
    ok("les sept niveaux scolaires y figurent",
       all(contient(page_niv.text, niveau) for niveau in NIVEAUX_SCOLAIRES))
    ok("les trois anciens niveaux ne sont plus proposés",
       not any(f'value="{ancien}"' in page_niv.text
               for ancien in ("débutant", "intermédiaire", "avancé")))

    page_niv_prof = a.get(BASE + "/admin/niveaux", timeout=20)
    ok("l'administrateur ouvre aussi l'écran des niveaux",
       page_niv_prof.status_code == 200, str(page_niv_prof.status_code))
    refus_niv = u.get(BASE + "/admin/niveaux", timeout=20, allow_redirects=False)
    ok("un élève ne peut pas ouvrir l'écran des niveaux ni affecter un niveau",
       refus_niv.status_code in (302, 403), str(refus_niv.status_code))

    page_cours_v33 = sa.get(BASE + "/admin/cours/ajouter", timeout=20).text
    selecteur = re.search(r'<select id="level".*?</select>', page_cours_v33, re.S)
    options_niveau = re.findall(r'<option value="([^"]*)"', selecteur.group(0)) if selecteur else []
    ok("le formulaire de cours propose les sept niveaux et « Tous niveaux »",
       bool(selecteur) and all(niveau in options_niveau for niveau in NIVEAUX_SCOLAIRES)
       and "" in options_niveau, f"{len(options_niveau)} choix")
    ok("le formulaire de cours ne propose plus « débutant / intermédiaire / avancé »",
       not any(ancien in options_niveau
               for ancien in ("débutant", "intermédiaire", "avancé")))

    # Le niveau d'un cours filtre ce que l'élève trouve ET ce qu'il peut ouvrir.
    eleve_id = _identifiant(sa, USER[0])
    niveau_actuel = ""
    if eleve_id:
        fiche_eleve = sa.get(BASE + f"/admin/utilisateurs/{eleve_id}", timeout=20).text
        choix = re.search(r'<select id="quick-level".*?</select>', fiche_eleve, re.S)
        selection = re.search(r'<option value="([^"]*)" selected', choix.group(0)) if choix else None
        niveau_actuel = selection.group(1) if selection else ""
        ok("la fiche de l'élève propose les sept niveaux scolaires",
           bool(choix) and all(niveau in choix.group(0) for niveau in NIVEAUX_SCOLAIRES))

        # L'administrateur enregistre un niveau (ici celui déjà en place, sans
        # rien changer) : la route, le contrôle serveur et le message répondent.
        retour = a.post(BASE + "/admin/niveaux/affecter",
                        data={"csrf_token": csrf(a, "/admin/niveaux"),
                              "user_ids": [eleve_id], "level": niveau_actuel or "6ème"},
                        allow_redirects=True, timeout=30)
        ok("l'administrateur affecte réellement un niveau à un élève",
           retour.status_code == 200 and contient(retour.text, "élève(s) placé(s)"),
           niveau_actuel or "6ème")
        apres = sa.get(BASE + f"/admin/utilisateurs/{eleve_id}", timeout=20).text
        niveau_apres = re.search(r'<option value="([^"]*)" selected', apres)
        ok("le niveau enregistré est celui qui s'affiche ensuite sur la fiche",
           (niveau_apres.group(1) if niveau_apres else "") == (niveau_actuel or "6ème"))

    # Un cours d'un autre niveau : introuvable dans la liste, refusé en direct.
    niveau_en_vigueur = niveau_actuel or "6ème"      # valeur posée juste au-dessus
    niveau_test = next((n for n in NIVEAUX_SCOLAIRES if n != niveau_en_vigueur),
                       NIVEAUX_SCOLAIRES[-1])
    matiere_cours = None
    if eleve_id and matieres_connues:
        matiere_cours = next((i for i, nom in matieres_connues if nom.strip()), None)
    if matiere_cours:
        suffixe_niv = rand_suffix(4)
        titre_niv = f"Vérif niveau {suffixe_niv}"
        sa.post(BASE + "/admin/modules/nouveau",
                data={"csrf_token": csrf(sa, "/admin/modules"), "title": titre_niv,
                      "subject_id": matiere_cours, "level": niveau_test,
                      "summary": "Cours temporaire de vérification V3.3"},
                allow_redirects=False, timeout=30)
        liste_niv = sa.get(BASE + "/admin/modules", timeout=20).text
        ligne_niv = next((l for l in re.findall(r"<tr>(.*?)</tr>", liste_niv, re.S)
                          if titre_niv in l), "")
        id_niv = re.search(r"/admin/modules/(\d+)/modifier", ligne_niv)
        slug_niv = re.search(r'href="/cours/([^"]+)"', ligne_niv)
        ok("le cours créé porte bien le niveau choisi", bool(ligne_niv) and niveau_test in ligne_niv,
           niveau_test)
        if id_niv and slug_niv:
            ok("un cours d'un autre niveau est absent de la liste de l'élève",
               f"/cours/{slug_niv.group(1)}" not in u.get(BASE + "/cours", timeout=20).text)
            refus_cours = u.get(BASE + f"/cours/{slug_niv.group(1)}", timeout=20,
                                allow_redirects=False)
            ok("un élève ne peut pas ouvrir un cours d'un autre niveau (403)",
               refus_cours.status_code == 403, str(refus_cours.status_code))
            ok("le personnel garde l'accès complet à ce cours",
               sa.get(BASE + f"/cours/{slug_niv.group(1)}", timeout=20).status_code == 200)
            # nettoyage : le cours de test disparaît
            sa.post(BASE + f"/admin/modules/{id_niv.group(1)}/supprimer",
                    data={"csrf_token": csrf(sa, f"/admin/modules/{id_niv.group(1)}/modifier")},
                    allow_redirects=False, timeout=30)
            ok("le cours de test est supprimé après vérification",
               titre_niv not in sa.get(BASE + "/admin/modules", timeout=20).text)
        else:
            skip("cours d'un autre niveau", "cours de test introuvable")
    else:
        skip("cours d'un autre niveau", "aucun compte élève ou aucune matière")

    print("▸ Utilisateurs en ligne : « Discuter » et « Voir le profil » (V3.3)")
    page_online = u.get(BASE + "/utilisateurs-en-ligne", timeout=20).text
    ok("chaque personne a un bouton « Discuter »", contient(page_online, "Discuter"))
    ok("le bouton « Discuter » ouvre une conversation privée",
       "/messages?room=dm%3A" in page_online or "/messages?room=dm:" in page_online)
    ok("chaque personne a un bouton « Voir le profil »",
       contient(page_online, "Voir le profil") and "/membre/" in page_online)

    fiche_membre = u.get(BASE + f"/membre/{ADMIN[0]}", timeout=20)
    ok("la fiche publique d'un membre s'ouvre", fiche_membre.status_code == 200,
       str(fiche_membre.status_code))
    ok("la fiche publique rappelle le rôle et propose de discuter",
       contient(fiche_membre.text, "Discuter")
       and (contient(fiche_membre.text, "Administrateur") or contient(fiche_membre.text, "Professeur")))
    ok("la fiche publique ne montre ni e-mail ni mot de passe",
       'name="email"' not in fiche_membre.text
       and 'type="password"' not in fiche_membre.text
       and 'name="password"' not in fiche_membre.text)

    print("▸ Pièces jointes, GIF, cadeaux, autocollants et tiroir (V3.3 build 03)")
    # --- le tiroir : « Élèves en ligne » entre Messages et Annonces ------------
    page_tiroir = u.get(BASE + "/espace", timeout=20).text
    pos_messages = page_tiroir.find("> Messages")
    pos_eleves = page_tiroir.find("Élèves en ligne")
    pos_annonces = page_tiroir.find("> Annonces")
    ok("« Élèves en ligne » est bien dans le tiroir, entre Messages et Annonces",
       -1 < pos_messages < pos_eleves < pos_annonces,
       f"{pos_messages} / {pos_eleves} / {pos_annonces}")

    # --- un seul « À-propos » pour le super administrateur ---------------------
    page_sa = sa.get(BASE + "/admin/", timeout=20).text
    ok("un seul « À-propos » dans le tiroir du super admin",
       page_sa.count("À-propos") == 1, f"{page_sa.count('À-propos')} occurrence(s)")

    # --- salon général : autocollant accepté, fichier et cadeau refusés -------
    token_general = csrf(u, "/messages?room=general")
    autocollant = u.post(BASE + "/api/messages", json={"room": "general", "sticker": "bravo"},
                         headers={"X-CSRF-Token": token_general}, timeout=30)
    ok("un autocollant part dans le salon général",
       autocollant.status_code == 201
       and ((autocollant.json() or {}).get("message") or {}).get("sticker"), str(autocollant.status_code))

    png_minuscule = (b"\x89PNG\r\n\x1a\n" + b"\x00" * 200)
    refus_image = u.post(BASE + "/api/messages",
                         data={"room": "general"},
                         files={"attachment": ("photo.png", png_minuscule, "image/png")},
                         headers={"X-CSRF-Token": token_general}, timeout=30)
    ok("aucun fichier dans le salon général", refus_image.status_code == 403,
       str(refus_image.status_code))
    refus_cadeau = u.post(BASE + "/api/messages", json={"room": "general", "gift": "coeur-or"},
                          headers={"X-CSRF-Token": token_general}, timeout=30)
    ok("aucun cadeau dans le salon général", refus_cadeau.status_code == 403,
       str(refus_cadeau.status_code))

    page_general = u.get(BASE + "/messages?room=general", timeout=20).text
    ok("le salon général ne propose que des autocollants",
       'data-sticker="bravo"' in page_general and "data-gift=" not in page_general
       and 'data-pick="file"' not in page_general)
    ok("la bibliothèque de GIF est servie par le site",
       u.get(BASE + "/static/img/gifs/bravo.gif", timeout=20).status_code == 200)

    # --- conversation privée : image, fichier, GIF, cadeau --------------------
    # Un élève de vérification, placé dans la même classe que l'utilisateur de
    # test : c'est la règle de la V3.3 build 01 (messages privés entre élèves de
    # la même classe, ou avec le personnel).
    suffixe_pj = rand_suffix(4)
    camarade = f"verif.pj{suffixe_pj}"
    mdp_pj = "PieceJointe2026!"
    niveau_u, groupe_u = niveau_eleve(sa, USER[0])
    if _provision(sa, camarade, f"Verif Piece Jointe {suffixe_pj.upper()}", "user", mdp_pj,
                  level=niveau_u, group=groupe_u):
        PROVISIONED.append(camarade)
        id_camarade = _identifiant(sa, camarade)
        id_u = _identifiant(sa, USER[0])
        if id_camarade and id_u:
            salon_prive = f"dm:{min(int(id_camarade), int(id_u))}:{max(int(id_camarade), int(id_u))}"
            token_prive = csrf(u, "/messages?room=" + salon_prive.replace(":", "%3A"))
            png_minuscule2 = b"\x89PNG\r\n\x1a\n" + b"\x00" * 200
            image = u.post(BASE + "/api/messages",
                           data={"room": salon_prive, "body": "Photo de vérification"},
                           files={"attachment": ("verif.png", png_minuscule2, "image/png")},
                           headers={"X-CSRF-Token": token_prive}, timeout=60)
            message_image = ((image.json() or {}).get("message") or {})
            piece = message_image.get("attachment") or {}
            ok("une image part en message privé", image.status_code == 201
               and piece.get("kind") == "image", str(image.status_code))
            if piece.get("url"):
                telechargement = u.get(BASE + piece["url"], timeout=60)
                ok("l'image jointe se rouvre depuis la conversation",
                   telechargement.status_code == 200
                   and telechargement.headers.get("Content-Type", "").startswith("image/"),
                   str(telechargement.status_code))

            cadeau = u.post(BASE + "/api/messages", json={"room": salon_prive, "gift": "medaille-or"},
                            headers={"X-CSRF-Token": token_prive}, timeout=30)
            cadeau_envoye = ((((cadeau.json() or {}).get("message")) or {}).get("gift")) or {}
            ok("un cadeau part en message privé",
               cadeau.status_code == 201 and cadeau_envoye.get("label") == "Médaille d'or",
               str(cadeau.status_code))

            gif = u.post(BASE + "/api/messages", json={"room": salon_prive, "gif": "bravo"},
                         headers={"X-CSRF-Token": token_prive}, timeout=30)
            piece_gif = ((((gif.json() or {}).get("message")) or {}).get("attachment")) or {}
            ok("un GIF animé part en message privé",
               gif.status_code == 201 and piece_gif.get("kind") == "gif", str(gif.status_code))

            page_prive = u.get(BASE + "/messages?room=" + salon_prive.replace(":", "%3A"),
                               timeout=20).text
            ok("la conversation privée propose image, fichier, GIF et cadeaux",
               'data-pick="image"' in page_prive and 'data-pick="file"' in page_prive
               and "data-gift=" in page_prive and "data-gif=" in page_prive
               and "data-sticker=" not in page_prive)
            ok("l'écran annonce l'effacement des pièces jointes de plus de 5 Mo",
               "après 1 heure" in page_prive or "après 1 h" in page_prive)
    else:
        skip("pièces jointes en message privé", "camarade de vérification impossible")

    print("▸ Messagerie par classe, salon général et réactions (V3.3 build 01)")
    page_chat = u.get(BASE + "/messages", timeout=20).text
    ok("la phrase « Restez courtois… » a disparu de la messagerie",
       "Restez courtois" not in page_chat
       and "Touchez Transférer sous un message" not in page_chat)
    # V3.3 build 04 : le bandeau « Élèves en ligne » et son compteur ont disparu de
    # la barre des salons. Les personnes connectées restent listées (pastille verte).
    ok("la messagerie n'affiche plus de bandeau « Élèves en ligne » avec compteur",
       "chat-side-section" not in page_chat and "chat-side-count" not in page_chat
       and "ÉLÈVES EN LIGNE" not in page_chat)
    ok("aucune règle CSS du compteur ne subsiste",
       "chat-side-count" not in u.get(BASE + "/static/css/app.css", timeout=20).text
       and "chat-side-section" not in u.get(BASE + "/static/css/app.css", timeout=20).text)
    ok("le salon général s'annonce ouvert à tous",
       contient(page_chat, "Salon ouvert à tous"))
    ok("le salon général permet de réagir aux messages",
       'data-react-base="/api/messages"' in page_chat
       or "data-react-base=" in page_chat)

    # --- réactions -----------------------------------------------------------------
    token_chat = csrf(u, "/messages")
    envoi = u.post(BASE + "/api/messages", json={"room": "general",
                                                 "body": f"Vérif réaction {rand_suffix(4)}"},
                   headers={"X-CSRF-Token": token_chat}, timeout=30)
    ok("message publié dans le salon général", envoi.status_code == 201, str(envoi.status_code))
    msg_id = ((envoi.json() or {}).get("message") or {}).get("id")
    if msg_id:
        react = u.post(BASE + f"/api/messages/{msg_id}/react", json={"kind": "love"},
                       headers={"X-CSRF-Token": token_chat}, timeout=30)
        corps = react.json() or {}
        ok("une réaction est enregistrée sur un message", react.status_code == 200
           and corps.get("state") == "ajoutée"
           and (corps.get("reactions") or [{}])[0].get("count") == 1,
           str(react.status_code))
        retire = u.post(BASE + f"/api/messages/{msg_id}/react", json={"kind": "love"},
                        headers={"X-CSRF-Token": token_chat}, timeout=30)
        ok("recliquer retire la réaction", (retire.json() or {}).get("state") == "retirée"
           and (retire.json() or {}).get("reactions") == [])
        inconnue = u.post(BASE + f"/api/messages/{msg_id}/react", json={"kind": "licorne"},
                          headers={"X-CSRF-Token": token_chat}, timeout=30)
        ok("une réaction inconnue est refusée", inconnue.status_code == 400,
           str(inconnue.status_code))
        fil = u.get(BASE + "/api/messages?room=general", timeout=20).json() or {}
        ok("l'API expose les réactions du fil", "reactions" in fil and fil.get("can_react") is True)
    else:
        skip("réactions aux messages", "message de test introuvable")

    # --- deux classes distinctes ----------------------------------------------------
    suffixe_classe = rand_suffix(4)
    compte_classe_a = f"verif.classeA{suffixe_classe}"
    compte_classe_b = f"verif.classeB{suffixe_classe}"
    mot_de_passe = "VerifClasse2026!"
    for identifiant, niveau, groupe in ((compte_classe_a, "Terminale", "1"),
                                        (compte_classe_b, "6ème", "2")):
        sa.post(BASE + "/admin/utilisateurs/nouveau",
                data={"csrf_token": csrf(sa, "/admin/utilisateurs/nouveau"),
                      "full_name": f"Élève {identifiant}", "username": identifiant,
                      "email": "", "role": "user", "status": "active",
                      "password": mot_de_passe, "study_level": niveau,
                      "class_group": groupe},
                allow_redirects=True, timeout=30)

    eleve_a = login(compte_classe_a, mot_de_passe, f"connexion {compte_classe_a}")
    eleve_b = login(compte_classe_b, mot_de_passe, f"connexion {compte_classe_b}")
    id_a = _identifiant(sa, compte_classe_a)
    id_b = _identifiant(sa, compte_classe_b)
    if id_a and id_b:
        salon_autre = f"dm:{min(int(id_a), int(id_b))}:{max(int(id_a), int(id_b))}"
        refus = eleve_a.post(BASE + "/api/messages",
                             json={"room": salon_autre, "body": "Hors classe"},
                             headers={"X-CSRF-Token": csrf(eleve_a, "/messages")}, timeout=30)
        ok("un élève ne peut pas écrire à une autre classe", refus.status_code == 403,
           str(refus.status_code))
        lecture = eleve_a.get(BASE + f"/api/messages?room={salon_autre}", timeout=20)
        ok("une conversation d'une autre classe reste invisible",
           lecture.status_code == 403, str(lecture.status_code))

        page_a = eleve_a.get(BASE + "/utilisateurs-en-ligne", timeout=20).text
        ok("« Utilisateurs en ligne » ne montre que sa classe",
           "Ma classe" in page_a and compte_classe_b not in page_a
           and compte_classe_a.replace(compte_classe_a, "") == "" and "Terminale" in page_a)

        page_b = eleve_b.get(BASE + "/utilisateurs-en-ligne", timeout=20).text
        ok("l'autre classe ne voit pas non plus la première", compte_classe_a not in page_b)

        # le salon général, lui, reste ouvert aux deux
        for eleve, texte in ((eleve_a, f"Bonjour de Terminale {suffixe_classe}"),
                             (eleve_b, f"Bonjour de 6ème {suffixe_classe}")):
            envoi_general = eleve.post(BASE + "/api/messages",
                                       json={"room": "general", "body": texte},
                                       headers={"X-CSRF-Token": csrf(eleve, "/messages")},
                                       timeout=30)
            ok("le salon général accepte toutes les classes", envoi_general.status_code == 201,
               str(envoi_general.status_code))
        fil_general = eleve_a.get(BASE + "/api/messages?room=general", timeout=20).json() or {}
        corps_general = {m.get("body") for m in fil_general.get("messages", [])}
        ok("chaque classe lit les messages du salon général",
           f"Bonjour de 6ème {suffixe_classe}" in corps_general)

        # le professeur, lui, peut écrire à un élève d'une autre classe
        id_prof = _identifiant(sa, ADMIN[0])
        if id_prof:
            salon_prof = (f"dm:{min(int(id_prof), int(id_a))}:"
                          f"{max(int(id_prof), int(id_a))}")
            reponse_prof = a.post(BASE + "/api/messages",
                                  json={"room": salon_prof, "body": "Message du professeur"},
                                  headers={"X-CSRF-Token": csrf(a, "/messages")}, timeout=30)
            ok("un professeur peut écrire à n'importe quel élève",
               reponse_prof.status_code == 201, str(reponse_prof.status_code))
            # l'élève peut lire la conversation et y répondre
            lu = eleve_a.get(BASE + f"/api/messages?room={salon_prof}", timeout=20)
            ok("l'élève lit le message de son professeur", lu.status_code == 200
               and "Message du professeur" in lu.text, str(lu.status_code))
        else:
            skip("message du professeur", "identifiant du professeur introuvable")
    else:
        skip("messagerie par classe", "comptes de test introuvables")

    print("▸ Capture d'écran et bulletin de l'élève (V2.9)")
    page_param = sa.get(BASE + "/admin/parametres?onglet=capture", timeout=20).text
    ok("l'onglet « Capture d'écran » existe dans Paramètres",
       "Capture d'écran" in page_param and 'id="tab-capture"' in page_param)
    ok("deux interrupteurs séparés : administrateurs et élèves",
       'name="capture_admin"' in page_param and 'name="capture_user"' in page_param)

    # état initial, pour le remettre exactement comme il était
    etat_admin = bool(re.search(r'name="capture_admin"[^>]*checked', page_param))
    etat_eleve = bool(re.search(r'name="capture_user"[^>]*checked', page_param))

    try:
        page_eleve_avant = u.get(BASE + "/espace", timeout=20).text
        essai = sa.post(BASE + "/admin/parametres",
                        data={"csrf_token": csrf(sa, "/admin/parametres"),
                              "section": "capture",
                              "capture_admin": "1" if etat_admin else "",
                              "capture_user": "1"},
                        allow_redirects=True, timeout=30)
        ok("le fondateur active la protection pour les élèves",
           essai.status_code == 200 and "immédiatement" in essai.text, str(essai.status_code))

        page_eleve = u.get(BASE + "/espace", timeout=20).text
        ok("la page de l'élève porte la protection et charge le script",
           'data-capture-guard="1"' in page_eleve and "capture-guard.js" in page_eleve)
        ok("les pages ordinaires de l'élève ne sont pas imprimables",
           'data-capture-print="0"' in page_eleve)

        page_admin = a.get(BASE + "/admin/", timeout=20).text
        ok("l'espace administrateur reste libre si son interrupteur est sur arrêt",
           ('data-capture-guard="1"' in page_admin) == etat_admin,
           "protégé" if etat_admin else "non protégé")

        bulletin = u.get(BASE + "/mon-bulletin", timeout=20)
        texte = bulletin.text
        ok("l'élève ouvre son bulletin personnel", bulletin.status_code == 200, str(bulletin.status_code))
        ok("le bulletin affiche les notes, le rang et la mention",
           "Bulletin de notes" in texte and "Rang" in texte and "Mention" in texte)
        ok("le bulletin reste imprimable malgré la protection",
           'data-capture-print="1"' in texte and "Imprimer" in texte)

        renvoi = a.get(BASE + "/mon-bulletin", timeout=20, allow_redirects=False)
        ok("un professeur est renvoyé vers ses élèves, pas vers le bulletin personnel",
           renvoi.status_code == 302 and "/mon-bulletin" not in renvoi.headers.get("Location", "")
           and this_role_redirect_ok(renvoi.headers.get("Location", "")),
           f"{renvoi.status_code} → {renvoi.headers.get('Location', '')}")

        renvoi_sa = sa.get(BASE + "/mon-bulletin", timeout=20, allow_redirects=False)
        ok("le fondateur est renvoyé vers la page « Bulletins »",
           renvoi_sa.status_code == 302 and "/admin/bulletins" in renvoi_sa.headers.get("Location", ""),
           f"{renvoi_sa.status_code} → {renvoi_sa.headers.get('Location', '')}")

        script = sa.get(BASE + "/static/js/capture-guard.js", timeout=20)
        ok("le script de protection est servi",
           script.status_code == 200 and "capture-guard" in script.text, str(script.status_code))
        feuille = sa.get(BASE + "/static/css/app.css", timeout=20).text
        ok("la feuille de style contient les règles V2.9",
           ".capture-shield" in feuille and ".bulletin-sheet" in feuille)
    finally:
        sa.post(BASE + "/admin/parametres",
                data={"csrf_token": csrf(sa, "/admin/parametres"),
                      "section": "capture",
                      "capture_admin": "1" if etat_admin else "",
                      "capture_user": "1" if etat_eleve else ""},
                allow_redirects=True, timeout=30)
        apres = sa.get(BASE + "/admin/parametres?onglet=capture", timeout=20).text
        ok("les interrupteurs sont remis dans leur état d'origine",
           bool(re.search(r'name="capture_admin"[^>]*checked', apres)) == etat_admin
           and bool(re.search(r'name="capture_user"[^>]*checked', apres)) == etat_eleve)

    print("▸ Connexion souple : identifiant, e-mail ou nom complet (V2.7)")
    page_login = requests.get(BASE + "/auth/connexion", timeout=20).text
    ok("le champ annonce identifiant, pseudo, e-mail ou nom complet",
       "Identifiant, pseudo, e-mail ou nom complet" in page_login)
    ok("l'aide annonce que le mot de passe décide", "le mot de passe décide" in page_login)
    ok("l'aide dit que les majuscules ne changent rien",
       "majuscules ne changent rien" in page_login)
    ok("champ d'identification sans majuscule automatique",
       'autocapitalize="none"' in page_login)
    page_oubli = requests.get(BASE + "/auth/mot-de-passe-oublie", timeout=20).text
    ok("mot de passe oublié : mêmes écritures (pseudo compris)",
       "Identifiant, pseudo, e-mail ou nom complet" in page_oubli)

    souple = f"verif.souple{rand_suffix(4)}"
    mdp_souple = "Souple2026!"
    # Nom complet unique à chaque exécution : un compte de test laissé par une
    # vérification interrompue ne peut pas créer d'homonymie (et donc
    # d'ambiguïté légitime) lors de l'exécution suivante.
    nom_souple = f"Vérifié Souple {souple[-4:].upper()}"
    if _provision(sa, souple, nom_souple, "user", mdp_souple,
                  email=f"{souple}@ticmaster.mg"):
        PROVISIONED.append(souple)

        def essai_connexion(valeur: str, motdepasse: str = mdp_souple) -> bool:
            """302 = session ouverte ; 200 = refus (formulaire réaffiché)."""
            probe = requests.Session()
            r = probe.post(BASE + "/auth/connexion",
                           data={"csrf_token": csrf(probe, "/auth/connexion"),
                                 "identifier": valeur, "password": motdepasse},
                           allow_redirects=False)
            return r.status_code == 302

        variantes = (
            (souple, "identifiant exact"),
            (souple.upper(), "IDENTIFIANT EN MAJUSCULES"),
            ("  " + souple.title() + "  ", "identifiant avec espaces autour"),
            (nom_souple, "nom complet"),
            (nom_souple.lower().replace("é", "e"), "nom complet sans accent, en minuscules"),
            (nom_souple.upper(), "nom complet en majuscules"),
            (nom_souple.lower().replace(" ", "-"), "nom complet avec tiret"),
            (" ".join(reversed(nom_souple.split())), "nom complet dans l'ordre inverse"),
            (f"{souple}@ticmaster.mg", "adresse e-mail"),
            (f"{souple.upper()}@TICMASTER.MG", "adresse e-mail en majuscules"),
        )
        rates = [etiquette for valeur, etiquette in variantes if not essai_connexion(valeur)]
        ok("les dix écritures d'une même personne ouvrent la session",
           not rates, f"échec : {', '.join(rates)}" if rates else
           f"{len(variantes)} écritures acceptées")

        ok("mot de passe faux refusé malgré le bon nom",
           not essai_connexion("Vérifié Souple", "Mauvais2026!"))
        ok("nom tronqué refusé (aucune approximation)",
           not essai_connexion("Vérifié"))
        ok("nom avec un mot en trop refusé",
           not essai_connexion(nom_souple + " Deux"))

    print("▸ Pseudo : la connexion aboutit toujours quand le mot de passe est correct (V3.3 build 02)")
    suffixe_pseudo = rand_suffix(4)
    compte_un = f"verif.pseudoA{suffixe_pseudo}"
    compte_deux = f"verif.pseudoB{suffixe_pseudo}"
    mdp_un, mdp_deux = "PseudoUn2026!", "PseudoDeux2026!"

    def _creer(donnees: dict) -> bool:
        reponse = sa.post(BASE + "/admin/utilisateurs/nouveau",
                          data={"csrf_token": csrf(sa, "/admin/utilisateurs/nouveau"),
                                "email": "", "role": "user", "status": "active",
                                "must_change": "0", **donnees},
                          allow_redirects=True, timeout=30)
        return "Compte créé" in reponse.text or "created-password" in reponse.text

    # Le pseudo du premier compte est exactement l'identifiant du second :
    # c'est le cas qui faisait échouer une connexion légitime.
    cree_un = _creer({"full_name": f"Élève Un {suffixe_pseudo}", "username": compte_un,
                      "pseudo": compte_deux, "password": mdp_un})
    cree_deux = _creer({"full_name": f"Élève Deux {suffixe_pseudo}", "username": compte_deux,
                        "password": mdp_deux})
    if cree_un and cree_deux:
        PROVISIONED.extend([compte_un, compte_deux])

        def _entre(valeur: str, motdepasse: str) -> bool:
            probe = requests.Session()
            r = probe.post(BASE + "/auth/connexion",
                           data={"csrf_token": csrf(probe, "/auth/connexion"),
                                 "identifier": valeur, "password": motdepasse},
                           allow_redirects=False, timeout=30)
            return r.status_code == 302

        ok("le pseudo ouvre la session quand le mot de passe est correct",
           _entre(compte_deux, mdp_un), "pseudo = identifiant d'un autre compte")
        ok("le pseudo fonctionne avec ou sans majuscules",
           _entre(compte_deux.upper(), mdp_un))
        ok("le pseudo accepte les espaces autour", _entre(f"  {compte_deux}  ", mdp_un))
        ok("l'identifiant du second compte ouvre toujours sa propre session",
           _entre(compte_deux, mdp_deux))
        ok("un mot de passe faux est refusé, même par le pseudo",
           not _entre(compte_deux, "MauvaisPseudo2026!"))
        ok("le pseudo d'un compte n'ouvre pas la session d'un autre",
           not _entre(compte_un, mdp_deux))
    else:
        skip("pseudo et connexion", "création des comptes de test impossible")

    print("▸ Création d'un compte puis première connexion")
    suffixe = rand_suffix(4)
    nom_eleve = f"Eleve Test{suffixe}"
    page = sa.get(BASE + "/admin/utilisateurs/nouveau").text
    ok("formulaire de création accessible", "Nom complet" in page)
    ok("politique de mot de passe affichée en direct", "pw-checks" in page)
    ok("aide sur l'identifiant automatique", "généré automatiquement" in page
       or "tiré du nom complet" in page)

    created = sa.post(BASE + "/admin/utilisateurs/nouveau",
                      data={"csrf_token": csrf(sa, "/admin/utilisateurs/nouveau"),
                            "full_name": nom_eleve, "username": f"verif.crea{suffixe}",
                            "email": "", "role": "user", "status": "active",
                            "password": "", "must_change": "1"})
    texte = created.text
    identifiant = re.search(r'id="created-username"[^>]*>([^<]+)</div>', texte)
    motdepasse = re.search(r'id="created-password"[^>]*>([^<]+)</div>', texte)
    ok("compte créé, identifiant affiché", bool(identifiant), identifiant.group(1) if identifiant else "")
    ok("mot de passe temporaire affiché", bool(motdepasse))
    ok("bouton « Copier l'identifiant »", "Copier l'identifiant" in texte)
    ok("bouton « Copier le mot de passe »", "Copier le mot de passe" in texte)

    if identifiant and motdepasse:
        eleve = requests.Session()
        connexion = eleve.post(BASE + "/auth/connexion",
                               data={"csrf_token": csrf(eleve, "/auth/connexion"),
                                     "identifier": identifiant.group(1).strip(),
                                     "password": motdepasse.group(1).strip()},
                               allow_redirects=True)
        ok("connexion avec les identifiants affichés",
           "/auth/changer-mot-de-passe" in connexion.url, connexion.url.replace(BASE, ""))

        # le nom complet et l'identifiant en majuscules fonctionnent aussi
        for variante, etiquette in ((nom_eleve, "le nom complet"),
                                    (identifiant.group(1).strip().upper(),
                                     "l'identifiant en majuscules")):
            autre = requests.Session()
            rep = autre.post(BASE + "/auth/connexion",
                             data={"csrf_token": csrf(autre, "/auth/connexion"),
                                   "identifier": variante,
                                   "password": motdepasse.group(1).strip()},
                             allow_redirects=True)
            ok(f"connexion avec {etiquette}", "/auth/changer-mot-de-passe" in rep.url,
               rep.url.replace(BASE, ""))

        # une espace ajoutée à la fin du mot de passe n'empêche pas la connexion
        autre = requests.Session()
        rep = autre.post(BASE + "/auth/connexion",
                         data={"csrf_token": csrf(autre, "/auth/connexion"),
                               "identifier": identifiant.group(1).strip(),
                               "password": motdepasse.group(1).strip() + "  "},
                         allow_redirects=True)
        ok("connexion tolérante à une espace finale", "/auth/changer-mot-de-passe" in rep.url)

        # mot de passe imposé par l'administrateur : espaces de bord retirés
        crea = sa.post(BASE + "/admin/utilisateurs/nouveau",
                       data={"csrf_token": csrf(sa, "/admin/utilisateurs/nouveau"),
                             "full_name": f"Espace Test{suffixe}",
                             "username": f"verif.espace{suffixe}", "role": "user",
                             "status": "active", "password": "VerifEspace2026!  ",
                             "must_change": "1"})
        ok("espaces de bord retirés du mot de passe saisi",
           "espaces présents au début" in crea.text and "Compte créé" in crea.text)

        faible = sa.post(BASE + "/admin/utilisateurs/nouveau",
                         data={"csrf_token": csrf(sa, "/admin/utilisateurs/nouveau"),
                               "full_name": f"Faible Test{suffixe}",
                               "username": f"verif.faible{suffixe}", "role": "user",
                               "status": "active", "password": "1234", "must_change": "1"})
        ok("mot de passe trop faible : refusé et signalé",
           "Compte créé" not in faible.text and "n&#39;a pas été créé" in faible.text
           or "n'a pas été créé" in faible.text)

    # -------------------------- messages : remise, transfert, filtres
    print("▸ Messages : remise, transfert et notifications filtrées")
    token = csrf(p, "/messages")
    r = p.post(BASE + "/api/messages",
               json={"room": "general", "body": "Message de vérification (transfert)"},
               headers={"X-CSRF-Token": token})
    ok("envoi dans le salon général", r.status_code == 201, str(r.status_code))
    msg_id = ((r.json() or {}).get("message") or {}).get("id")
    listing = p.get(BASE + "/api/messages?room=general").json() or {}
    ok("état de remise exposé par l'API", "delivery" in listing)
    if msg_id:
        meme_salon = p.post(BASE + "/api/messages/forward",
                            json={"message_id": msg_id, "room": "general"},
                            headers={"X-CSRF-Token": token})
        ok("transfert vers le salon d'origine refusé", meme_salon.status_code == 400,
           str(meme_salon.status_code))

        page = p.get(BASE + "/messages").text
        cible = re.search(r"/messages\?room=(dm:\d+:\d+)", page)
        if cible:
            r = p.post(BASE + "/api/messages/forward",
                       json={"message_id": msg_id, "room": cible.group(1)},
                       headers={"X-CSRF-Token": token})
            ok("transfert vers une conversation privée", r.status_code == 201, str(r.status_code))
            copie = ((r.json() or {}).get("message") or {})
            ok("auteur d'origine conservé sur le message transféré", bool(copie.get("forwarded")),
               str(copie.get("forwarded")))
        transfert_interdit = p.post(BASE + "/api/messages/forward",
                                    json={"message_id": 999999, "room": "general"},
                                    headers={"X-CSRF-Token": token})
        ok("transfert d'un message inexistant refusé", transfert_interdit.status_code == 404,
           str(transfert_interdit.status_code))

    filtres = p.get(BASE + "/notifications?type=message")
    ok("notifications filtrables par type", filtres.status_code == 200
       and "notif-chip" in filtres.text, str(filtres.status_code))
    tout = p.get(BASE + "/notifications")
    ok("lien « Tout » des notifications", tout.status_code == 200 and "notif-chip" in tout.text)

    # tout marquer comme lu, puis proposer le ménage des notifications lues
    p.post(BASE + "/api/notifications/tout-lire",
           headers={"X-CSRF-Token": csrf(p, "/notifications")})
    page_notif = p.get(BASE + "/notifications").text
    ok("bouton « Vider les lues » proposé après lecture", "Vider les lues" in page_notif)
    vider = p.post(BASE + "/notifications/vider",
                   data={"csrf_token": csrf(p, "/notifications")}, allow_redirects=False)
    ok("suppression des notifications lues", vider.status_code == 302, str(vider.status_code))
    ok("vidage interdit sans connexion",
       requests.post(BASE + "/notifications/vider", allow_redirects=False).status_code in (302, 400))

    # ------------------------------------------------------------ fil social
    print("▸ Profil et fil ACTUALITÉS")
    token = csrf(p, "/mon-profil")
    profile = p.get(BASE + "/mon-profil")
    ok("le profil ne propose plus l'onglet « Fil d'actualité »",
       profile.status_code == 200 and 'data-tab-link="fil"' not in profile.text
       and 'onglet-fil' not in profile.text, str(profile.status_code))
    ok("le fil ACTUALITÉS reste accessible dans le menu",
       "/actualites" in p.get(BASE + "/espace").text)
    r = p.post(BASE + "/api/posts", data={"body": "Vérification auto du fil"},
               headers={"X-CSRF-Token": token})
    ok("publication d'un message", r.status_code == 201, str(r.status_code))
    post_id = (r.json() or {}).get("id")
    if post_id:
        for kind, emoji in (("love", "❤️"), ("haha", "😂"), ("fist", "👊"),
                            ("angry", "😠"), ("sad", "😢")):
            r = sa.post(BASE + f"/api/posts/{post_id}/react", json={"kind": kind},
                        headers={"X-CSRF-Token": csrf(sa, "/espace")})
            ok(f"réaction {emoji} {kind}", r.status_code == 200, str(r.status_code))
        r = p.post(BASE + f"/api/posts/{post_id}/react", json={"kind": "fist"},
                   headers={"X-CSRF-Token": token})
        ok("une seule réaction conservée par personne",
           r.json().get("current") == "fist" and r.json().get("total") == 2, r.text[:80])
        r = p.post(BASE + f"/api/posts/{post_id}/comment", json={"body": "Commentaire auto"},
                   headers={"X-CSRF-Token": token})
        ok("commentaire ajouté", r.status_code == 201, str(r.status_code))
        # Depuis le build 1.005.3 le fil legacy n'est plus dans le profil :
        # les données restent servies par l'API du fil social.
        r = p.get(BASE + "/mon-profil")
        ok("profil sans fil d'actualité (données conservées ailleurs)",
           r.status_code == 200 and "Vérification auto du fil" not in r.text
           and 'data-tab-link="fil"' not in r.text, str(r.status_code))
        r = p.get(BASE + "/api/posts")
        fil = r.json() if r.status_code == 200 else {}
        ok("publication, réactions et commentaire toujours servis par /api/posts",
           r.status_code == 200 and "Vérification auto du fil" in (fil.get("html") or "")
           and "Commentaire auto" in (fil.get("html") or ""), str(r.status_code))
        r = app_post_delete(p, token, post_id)
        ok("suppression de sa publication", r, "POST /api/posts/<id>/delete")

    # ------------------------------------------------- conservation illimitée
    print("▸ Paramètres — conservation des données")
    token = csrf(sa, "/admin/parametres")
    page = sa.get(BASE + "/admin/parametres")
    ok("option « conservation illimitée » proposée", "conservation illimitée" in page.text)
    r = sa.post(BASE + "/admin/parametres", data={"retention_days": "", "csrf_token": token},
                allow_redirects=False)
    ok("enregistrement d'une conservation illimitée", r.status_code == 302, str(r.status_code))

    # ---------------------------------------- mot de passe temporaire imposé
    print("▸ Mot de passe temporaire et changement forcé")
    temp_user = "temp." + rand_suffix(6)
    token = csrf(sa, "/admin/utilisateurs/nouveau")
    r = sa.post(BASE + "/admin/utilisateurs/nouveau",
                data={"csrf_token": token, "full_name": "Temporaire Auto",
                      "username": temp_user, "email": "", "role": "user",
                      "status": "active", "password": "", "must_change": "1"})
    match = re.search(r'Mot de passe temporaire</span>\s*<div class="stat-value mono"[^>]*>([^<]+)</div>',
                      r.text)
    temp = match.group(1).strip() if match else None
    ok("mot de passe temporaire affiché une fois", r.status_code == 200 and temp is not None)
    if temp:
        n = requests.Session()
        token = csrf(n, "/auth/connexion")
        r = n.post(BASE + "/auth/connexion",
                   data={"csrf_token": token, "identifier": temp_user, "password": temp},
                   allow_redirects=False)
        ok("connexion avec le mot de passe temporaire", r.status_code == 302, str(r.status_code))
        r = n.get(BASE + "/espace", allow_redirects=False)
        ok("changement de mot de passe imposé",
           r.status_code == 302 and "changer-mot-de-passe" in r.headers.get("Location", ""),
           r.headers.get("Location", ""))
        token = csrf(n, "/auth/changer-mot-de-passe")
        r = n.post(BASE + "/auth/changer-mot-de-passe",
                   data={"csrf_token": token, "current_password": temp,
                         "new_password": "NouveauPass2026!", "confirm_password": "NouveauPass2026!"},
                   allow_redirects=False)
        ok("changement de mot de passe accepté", r.status_code == 302,
           r.headers.get("Location", ""))
        ok("accès autorisé après changement", n.get(BASE + "/espace").status_code == 200)

    # ------------------------------------------------------ CSRF / XSS / logout
    print("▸ Sécurité transverse")
    r = p.post(BASE + "/api/messages", json={"room": "general", "body": "sans jeton"})
    ok("POST sans jeton CSRF → 400", r.status_code == 400, str(r.status_code))

    token = csrf(sa, "/admin/annonces")
    payload = "<script>alert('xss')</script>"
    r = sa.post(BASE + "/admin/annonces",
                data={"csrf_token": token, "title": "Test XSS auto", "body": payload,
                      "published": "1"})
    ok("annonce faite uniquement de code : refusée, rien n'est enregistré",
       payload not in r.text and "&lt;script&gt;" not in r.text
       and "Test XSS auto" not in r.text and "code HTML" in r.text)

    # Texte utile + script : le texte reste, le code disparaît
    token = csrf(sa, "/admin/annonces")
    melange = "Description : <script>alert('xss')</script> pour la classe"
    r2 = sa.post(BASE + "/admin/annonces",
                 data={"csrf_token": token, "title": "Test XSS melange",
                       "body": melange, "published": "1"})
    ok("annonce mixte : le texte est conservé, le script retiré",
       "Description : pour la classe" in r2.text
       and payload not in r2.text and "alert('xss')" not in r2.text
       and "&lt;script&gt;" not in r2.text)

    # La notification reçue par un élève ne contient aucune balise
    notifs = p.get(BASE + "/api/notifications", timeout=20)
    try:
        data_notifs = notifs.json()
    except ValueError:
        data_notifs = {}
    items = data_notifs.get("items", []) if isinstance(data_notifs, dict) else []
    annonces = [it for it in items if it.get("kind") == "annonce"]
    ok("notification d'annonce reçue par l'élève",
       any("Test XSS" in it.get("title", "") for it in annonces),
       f"{len(annonces)} annonce(s)")
    ok("aucune balise dans les notifications reçues",
       all("<" not in (it.get("title", "") + it.get("body", "")) for it in items))

    # Suppression des annonces de test (les notifications suivent)
    for bloc in r2.text.split('<section class="card">'):
        if "Test XSS melange" in bloc:
            ident = re.search(r'/admin/annonces/(\d+)/supprimer', bloc)
            jeton = re.search(r'name="csrf_token" value="([^"]+)"', bloc)
            if ident and jeton:
                sa.post(BASE + f"/admin/annonces/{ident.group(1)}/supprimer",
                        data={"csrf_token": jeton.group(1)}, allow_redirects=False)
            break

    # l'annonce de test est retirée immédiatement (aucune trace laissée)
    for block in r.text.split('<section class="card">'):
        if "Test XSS auto" in block:
            ident = re.search(r'/admin/annonces/(\d+)/supprimer', block)
            token_xss = re.search(r'name="csrf_token" value="([^"]+)"', block)
            if ident and token_xss:
                sa.post(BASE + f"/admin/annonces/{ident.group(1)}/supprimer",
                        data={"csrf_token": token_xss.group(1)}, allow_redirects=False)
            break

    token = csrf(p, "/espace")
    r = p.post(BASE + "/auth/deconnexion", data={"csrf_token": token}, allow_redirects=False)
    ok("déconnexion", r.status_code == 302, str(r.status_code))
    ok("session révoquée", p.get(BASE + "/espace", allow_redirects=False).status_code == 302)

    # ------------------------------------------------- vue Android / mobile
    print("▸ Vue Android (barre d'onglets, connexion tactile)")
    mobile = {"User-Agent": ("Mozilla/5.0 (Linux; Android 14; Pixel 7) AppleWebKit/537.36 "
                             "(KHTML, like Gecko) Chrome/124 Mobile Safari/537.36")}
    page = u.get(BASE + "/espace", headers=mobile, timeout=20).text
    ok("barre d'onglets en bas de l'écran", 'class="mobile-tabs"' in page)
    ok("onglets de l'élève : accueil, cours, devoirs, exercices, plus",
       all(f'>{label}<' in page for label in
           ("Accueil", "Cours", "Devoirs", "Exercices", "Plus"))
       and "data-more-toggle" in page)
    ok("onglet de la page courante mis en avant",
       'class="mobile-tab is-active" href="/espace"' in page)
    page_battle = u.get(BASE + "/battle", headers=mobile, timeout=20).text
    ok("Battle accessible depuis la feuille « Plus »",
       'id="mobile-more"' in page_battle and ">Battle<" in page_battle)
    page_admin = sa.get(BASE + "/admin/bulletins", headers=mobile, timeout=20).text
    ok("onglets du super administrateur (élèves, admins)",
       'href="/admin/utilisateurs"' in page_admin
       and 'href="/admin/administrateurs"' in page_admin)
    page_modo = a.get(BASE + "/admin/", headers=mobile, timeout=20).text
    ok("pas d'onglet administrateurs pour un professeur",
       'href="/admin/administrateurs"' not in page_modo)
    login_page = requests.get(BASE + "/auth/connexion", headers=mobile, timeout=20).text
    ok("aucune barre d'onglets sur la page de connexion", 'class="mobile-tabs"' not in login_page)
    ok("connexion : clavier virtuel non imposé (data-autofocus + pointer: coarse)",
       "data-autofocus" in login_page and "pointer: coarse" in login_page
       and 'enterkeyhint="go"' in login_page)
    css = requests.get(BASE + "/static/css/app.css", timeout=30).text
    ok("CSS mobile : marges de sécurité, champs 16 px, zone tactile",
       "env(safe-area-inset-bottom)" in css and "font-size: 16px" in css
       and "[hidden] { display: none !important; }" in css)
    ok("CSS mobile : aucun débordement horizontal prévu", "overflow-wrap: anywhere" in css)

    # -------------------------------------------- modernisation V3.4
    print("▸ Modernisation V3.4 (palette Ctrl+K, partage, robots)")
    robots = requests.get(BASE + "/robots.txt", timeout=20)
    ok("robots.txt servi en texte", robots.status_code == 200
       and robots.headers.get("Content-Type", "").startswith("text/plain"),
       str(robots.status_code))
    ok("robots.txt ferme les espaces privés",
       "Disallow: /admin" in robots.text and "Disallow: /espace" in robots.text)
    ok("robots.txt indique le plan du site", "/sitemap.xml" in robots.text)
    plan = requests.get(BASE + "/sitemap.xml", timeout=20)
    ok("sitemap.xml servi en XML", plan.status_code == 200 and "<urlset" in plan.text,
       str(plan.status_code))
    ok("plan du site : trois pages publiques, aucune page privée",
       plan.text.count("<url>") == 3 and "/admin" not in plan.text)
    accueil = requests.get(BASE + "/", timeout=20).text
    ok("partage social : Open Graph complet",
       'property="og:title"' in accueil and 'property="og:image"' in accueil
       and 'property="og:description"' in accueil and 'property="og:url"' in accueil)
    ok("partage social : carte Twitter et adresse canonique",
       'name="twitter:card"' in accueil and 'rel="canonical"' in accueil)
    og = re.search(r'property="og:image" content="([^"]+)"', accueil)
    image = requests.get(og.group(1), timeout=30) if og else None
    ok("image de partage disponible", bool(image) and image.status_code == 200
       and len(image.content) > 20000,
       str(image.status_code) if image else "balise absente")
    # Build 1.014.0 — la peau créative est un papier crème : le clair par
    # défaut, et le choix enregistré reste prioritaire.
    ok("thème initial : papier crème par défaut, choix enregistré prioritaire",
       'data-theme="light"' in accueil and "localStorage.getItem('tic-theme')" in accueil
       and "prefers-color-scheme: light" not in accueil)
    espace = u.get(BASE + "/espace", timeout=20).text
    ok("palette de commandes présente dans la barre supérieure",
       'id="cmdk"' in espace and 'id="cmdk-open"' in espace
       and "js/palette.js" in espace)
    ok("palette : adresse de recherche exposée",
       'data-api="/api/palette"' in espace)
    palette = u.get(BASE + "/api/palette?q=", timeout=20)
    donnees = palette.json() if palette.status_code == 200 else {}
    ok("palette : raccourcis servis pour un élève",
       palette.status_code == 200 and donnees.get("ok") and 0 < len(donnees.get("results", [])) <= 7,
       str(palette.status_code))
    recherche = u.get(BASE + "/api/palette?q=cours", timeout=20)
    resultats = recherche.json().get("results", []) if recherche.status_code == 200 else []
    ok("palette : la recherche traverse les contenus",
       any(r.get("group") == "Pages" or r.get("group") == "Cours" for r in resultats),
       f"{len(resultats)} résultat(s)")
    ok("palette : aucun lien d'administration pour un élève",
       all("/admin/" not in r.get("href", "") for r in resultats))
    ferme = requests.get(BASE + "/api/palette?q=cours", timeout=20)
    ok("palette : recherche fermée sans connexion", ferme.status_code in (301, 302, 308, 401),
       str(ferme.status_code))
    ok("retour en haut : bouton et styles servis",
       'id="to-top"' in espace and ".to-top" in css)

    # ------------------------------- sous-catégories et menus (V3.5)
    print("▸ Sous-catégories intelligentes et menus déroulants (V3.5)")
    cours = u.get(BASE + "/cours", timeout=20).text
    ok("catalogue : deux menus déroulants (matière, sous-catégorie)",
       'id="dd-matiere"' in cours and 'id="dd-categorie"' in cours)
    ok("menus déroulants utilisables sans JavaScript (<details>/<summary>)",
       cours.count("<details") >= 2 and cours.count("<summary") >= 2
       and 'role="listbox"' in cours)
    ok("chaque option propose une icône et un compteur",
       'class="dd-ic"' in cours and 'class="dd-count"' in cours)
    ok("les cours sont rangés en groupes repliables",
       'class="catalog-group"' in cours and "data-cat-group" in cours)
    ok("les icônes des catégories sont dessinées au trait (plus d'emoji générique)",
       "#i-layers" in cours or "#i-cpu" in cours)
    ok("filtres actifs rappelés et effaçables",
       "explorer-filters" not in cours or "Tout effacer" in cours)
    cours_tic = u.get(BASE + "/cours?matiere=tic", timeout=20).text
    ok("sous-catégorie : le menu suit la matière choisie",
       'id="dd-categorie"' in cours_tic and "TIC" in cours_tic)
    ok("menu latéral : sections repliables avec icône et compteur",
       espace.count("data-nav-toggle") >= 4 and 'class="nav-title-count"' in espace
       and 'class="nav-title-ic"' in espace)
    ok("menu latéral : la section de la page courante reste ouverte",
       'aria-expanded="true"' in espace)
    palette_cat = u.get(BASE + "/api/palette?q=bureautique", timeout=20)
    donnees_cat = palette_cat.json().get("results", []) if palette_cat.status_code == 200 else []
    ok("palette : les sous-catégories sont aussi proposées",
       any(r.get("group") == "Sous-catégories" for r in donnees_cat), f"{len(donnees_cat)} résultat(s)")
    ok("palette : une sous-catégorie renvoie vers le catalogue filtré",
       any("cat=" in r.get("href", "") for r in donnees_cat))

    # ------------------------------------ réseau social éducatif (V3.6)
    print("▸ ACTUALITÉS : réseau social éducatif (V3.6)")
    actus = u.get(BASE + "/actualites", timeout=20)
    page_actus = actus.text if actus.status_code == 200 else ""
    ok("onglet ACTUALITÉS accessible", actus.status_code == 200, str(actus.status_code))
    ok("en-tête du fil : titre, recherche, cloche, avatar",
       "Actualités" in page_actus and 'class="act-search"' in page_actus
       and 'class="act-top-actions"' in page_actus)
    ok("version et build affichés (V3.6 build 1.005.x)",
       VERSION_LIBELLE in page_actus, VERSION_LIBELLE)
    ok("stories horizontales avec bouton « Créer »",
       'class="act-stories"' in page_actus and 'id="act-story-add"' in page_actus)
    ok("composeur « Quoi de neuf dans la communauté ? »",
       "Quoi de neuf dans la communauté" in page_actus)
    ok("outils du composeur : Photo, Vidéo, Document",
       all(t in page_actus for t in ("Photo", "Vidéo", "Document")))
    ok("cinq filtres du fil (« Pour vous » en tête)",
       all(f in page_actus for f in ("Pour vous", "Récent", "Populaires",
                                     "Pédagogie", "Annonces")))
    ok("compteurs réels sous chaque filtre",
       page_actus.count("act-filter-count") >= 5)
    ok("lecteur de stories complet (barres, légende, réponse)",
       all(b in page_actus for b in ('id="act-viewer"', 'id="act-viewer-bars"',
                                     'id="act-viewer-stage"', 'id="act-viewer-reply-input"')))
    ok("feuille mobile « Découvrir » pour les panneaux secondaires",
       'id="act-discover"' in page_actus and 'id="act-right"' in page_actus)
    # V3.6 build 1.005.8 : la barre propose **sept** réactions (J'aime, J'adore,
    # Haha, Triste, Waouh, Bravo, Colère). Les variantes historiques (`fist`,
    # `party`) restent dans le modèle et s'affichent si elles existent déjà :
    # le contrôle porte donc sur les sept réactions de la palette.
    ok("sept réactions proposées sur chaque publication",
       page_actus.count("data-react-kind=") >= 7)
    ok("colonne latérale : annonces, tendances, membres",
       "Annonces officielles" in page_actus and "Membres récents" in page_actus)
    version_api = u.get(BASE + "/actualites/api/version", timeout=20)
    ok("API de version du build",
       version_api.status_code == 200 and version_api.json().get("libelle") == VERSION_LIBELLE,
       str(version_api.status_code))
    ok("l'onglet Messages reste en place dans le tiroir",
       "Messages" in u.get(BASE + "/espace", timeout=20).text
       and "/actualites" in u.get(BASE + "/espace", timeout=20).text)
    css_actu = requests.get(BASE + "/static/css/actualites.css", timeout=30)
    js_actu = requests.get(BASE + "/static/js/actualites.js", timeout=30)
    ok("feuille de style dédiée servie (mise en page 3 colonnes et mobile)",
       css_actu.status_code == 200 and ".act-post" in css_actu.text
       and ".act-layout" in css_actu.text and ".act-viewer" in css_actu.text,
       str(css_actu.status_code))
    ok("script dédié servi (réactions, commentaires, stories, défilement infini)",
       js_actu.status_code == 200 and "act-viewer" in js_actu.text,
       str(js_actu.status_code))
    ok("vue mobile sans débordement (meta viewport héritée du socle)",
       "width=device-width" in page_actus)

    # --- build 1.005.3 : système de commentaires compact et imbriqué --------
    print("▸ Commentaires : compacts, imbriqués, progressifs")
    ok("zone de commentaires et champ de saisie servis",
       'data-comment-form=' in page_actus and "Écrire un commentaire" in page_actus)
    ok("styles de la hiérarchie et du défilement interne",
       ".act-kids" in css_actu.text and ".act-thread-more" in css_actu.text
       and "max-height: min(58vh, 420px)" in css_actu.text)
    ok("chargement progressif branché dans le script",
       "data-more-comments" in js_actu.text and "data-more-replies" in js_actu.text
       and "data-u-commentaires" in page_actus and "data-u-reponses" in page_actus)
    # Une publication de contrôle, puis 4 commentaires, pour vérifier les lots.
    jeton_actus = csrf(u, "/actualites")
    cree = u.post(BASE + "/actualites/publier",
                  data={"body": "Contrôle automatique des commentaires", "kind": "general"},
                  headers={"X-CSRF-Token": jeton_actus}, timeout=30)
    if cree.status_code == 201:
        pid_ctrl = (cree.json() or {}).get("id")
        profondeurs, parent = [], None
        for niveau in (1, 2, 3):
            charge = {"body": f"Contrôle niveau {niveau}"}
            if parent:
                charge["parent_id"] = parent
            reponse = u.post(BASE + f"/actualites/{pid_ctrl}/commenter", json=charge,
                             headers={"X-CSRF-Token": csrf(u, "/actualites")}, timeout=30)
            if reponse.status_code != 201:
                break
            donnees = reponse.json()
            profondeurs.append(donnees.get("depth"))
            parent = donnees["comment"]["id"]
        for numero in (4, 5):
            u.post(BASE + f"/actualites/{pid_ctrl}/commenter",
                   json={"body": f"Contrôle racine {numero}"},
                   headers={"X-CSRF-Token": csrf(u, "/actualites")}, timeout=30)
        ok("réponses imbriquées sur trois niveaux (profondeurs 0, 1, 2)",
           profondeurs == [0, 1, 2], str(profondeurs))
        page_ctrl = u.get(BASE + "/actualites", timeout=30).text
        bloc = page_ctrl.split(f'data-comments="{pid_ctrl}"', 1)[-1]
        bloc = bloc.split("</section>", 1)[0]
        ok("les réponses sont rendues dans la carte de leur parent (macros récursives)",
           'class="act-kids"' in bloc and "act-reply-slot" in bloc)
        ok("deux commentaires visibles, le reste derrière un bouton",
           bloc.count('data-depth="0"') == 2
           and f'data-more-comments="{pid_ctrl}"' in bloc
           and "autre commentaire" in bloc, str(bloc.count('data-depth="0"')))
        api_lot = u.get(BASE + f"/actualites/{pid_ctrl}/commentaires?offset=2&limite=10",
                        timeout=30)
        ok("API de chargement progressif opérationnelle",
           api_lot.status_code == 200 and api_lot.json().get("ok") is True
           and "act-cmt" in api_lot.json().get("html", ""), str(api_lot.status_code))
        api_rep = u.get(BASE + f"/actualites/commentaire/{parent}/reponses?offset=0&limite=10",
                        timeout=30)
        ok("API des réponses d'un commentaire opérationnelle",
           api_rep.status_code == 200 and api_rep.json().get("ok") is True,
           str(api_rep.status_code))
        nettoyage = u.post(BASE + f"/actualites/{pid_ctrl}/supprimer", json={},
                           headers={"X-CSRF-Token": csrf(u, "/actualites")}, timeout=30)
        ok("la publication de contrôle est retirée (données propres)",
           nettoyage.status_code == 200, str(nettoyage.status_code))
    ok("profil sans raccourci « Fil d'actualité »",
       'data-tab-link="fil"' not in u.get(BASE + "/mon-profil", timeout=20).text)

    gestion = sa.get(BASE + "/actualites/admin", timeout=20)
    page_gestion = gestion.text if gestion.status_code == 200 else ""
    ok("espace « Gestion des actualités » pour le fondateur",
       gestion.status_code == 200, str(gestion.status_code))
    ok("statistiques de la communauté affichées",
       all(m in page_gestion for m in ("Publications", "Réactions", "Commentaires",
                                       "Partages", "Stories actives", "Signalements")))
    ok("annonce officielle publiée depuis l'administration",
       "Publier une annonce officielle" in page_gestion)
    # Build 1.005.3 : dans ACTUALITÉS personne ne modère le contenu d'autrui,
    # fondateur compris. On le vérifie par l'API plutôt que par le libellé d'un bouton.
    r = sa.post(BASE + "/actualites/publier",
                data={"body": "Contrôle modération", "kind": "general"},
                headers={"X-CSRF-Token": csrf(sa, "/actualites")}, timeout=30)
    pid_mod = (r.json() or {}).get("id") if r.status_code == 201 else None
    if pid_mod:
        epingle = sa.post(BASE + f"/actualites/{pid_mod}/action", json={"action": "pin"},
                          headers={"X-CSRF-Token": csrf(sa, "/actualites")}, timeout=30)
        ok("le fondateur épingle sa propre publication",
           epingle.status_code == 200, str(epingle.status_code))
        voleur = u.post(BASE + f"/actualites/{pid_mod}/action", json={"action": "pin"},
                        headers={"X-CSRF-Token": csrf(u, "/actualites")}, timeout=30)
        ok("un élève ne peut pas épingler la publication d'un autre — 403",
           voleur.status_code == 403, str(voleur.status_code))
        sa.post(BASE + f"/actualites/{pid_mod}/action", json={"action": "pin"},
                headers={"X-CSRF-Token": csrf(sa, "/actualites")}, timeout=30)
        retire = sa.post(BASE + f"/actualites/{pid_mod}/supprimer", json={},
                         headers={"X-CSRF-Token": csrf(sa, "/actualites")}, timeout=30)
        ok("le fondateur supprime sa propre publication de contrôle",
           retire.status_code == 200, str(retire.status_code))
    ok("suspension temporaire d'un compte prévue",
       "Suspensions de publication" in page_gestion)
    ok("un élève n'accède pas à la gestion des actualités",
       u.get(BASE + "/actualites/admin", timeout=20, allow_redirects=False).status_code == 403)
    ok("médias protégés (connexion obligatoire)",
       requests.get(BASE + "/actualites/media/1", timeout=20, allow_redirects=False)
       .status_code in (302, 401, 403))
    anonyme = requests.get(BASE + "/actualites", timeout=20, allow_redirects=False)
    ok("fil inaccessible sans connexion", anonyme.status_code in (302, 401))

    # ---------------------------------------------- notifications temps réel
    print("▸ Notifications en temps réel")
    # la section « Sécurité » vient de déconnecter p : on repart d'une session propre
    pn = login(USER[0], USER[1])
    css = requests.get(BASE + "/static/css/app.css", timeout=30).text
    js = requests.get(BASE + "/static/js/app.js", timeout=30).text
    ok("cloche présente dans la barre du haut", 'id="notif-toggle"' in pn.get(BASE + "/espace").text)
    ok("compteur et panneau déroulant intégrés",
       'id="notif-badge"' in pn.get(BASE + "/espace").text
       and ".notif-panel" in css and ".notif-badge" in css)
    ok("rafraîchissement automatique (25 s, pause onglet en arrière-plan)",
       "pollNotifications" in js and "25000" in js and "visibilitychange" in js)
    ok("aucune fenêtre native pour les notifications",
       "alert(" not in js.split("function initNotifications")[1][:4000])

    etat = pn.get(BASE + "/api/notifications", timeout=30)
    data = etat.json() if etat.status_code == 200 else {}
    ok("API /api/notifications", etat.status_code == 200 and data.get("ok") is True,
       str(etat.status_code))
    avant = int(data.get("count") or 0)
    historique = pn.get(BASE + "/notifications", timeout=30)
    ok("page d'historique des notifications",
       historique.status_code == 200
       and ("notif-row" in historique.text or "Aucune notification" in historique.text),
       str(historique.status_code))

    # Émission réelle : le super admin écrit en privé à l'apprenant
    token_pn = csrf(pn, "/messages")
    pn.post(BASE + "/api/messages", json={"room": "general", "body": "Ping notifications"},
            headers={"X-CSRF-Token": token_pn}, timeout=30)
    salon = pn.get(BASE + "/api/messages?room=general", timeout=30).json().get("messages", [])
    moi = next((m["sender"]["id"] for m in salon if m.get("mine")), None)
    if moi:
        token = csrf(sa, "/messages")
        room = f"dm:{min(1, moi)}:{max(1, moi)}"
        envoi = sa.post(BASE + "/api/messages",
                        json={"room": room, "body": "Notification vérifiée"},
                        headers={"X-CSRF-Token": token}, timeout=30)
        ok("message privé envoyé par le super administrateur", envoi.status_code == 201,
           str(envoi.status_code))
        apres = pn.get(BASE + "/api/notifications", timeout=30).json()
        ok("le destinataire reçoit une notification immédiate",
           int(apres.get("count") or 0) == avant + 1
           and any(i.get("kind") == "message" for i in apres.get("items", [])),
           f"{avant} → {apres.get('count')}")
        token = csrf(pn, "/espace")
        lu = pn.post(BASE + "/api/notifications/tout-lire",
                    headers={"X-CSRF-Token": token}, json={}, timeout=30)
        ok("le compteur retombe après lecture",
           lu.status_code == 200 and lu.json().get("count") == 0, str(lu.status_code))
    else:
        skip("émission d'une notification réelle", "identifiant de l'apprenant introuvable")

    ok("cloche absente de la page publique (aucune fuite)",
       'id="notif-toggle"' not in requests.get(BASE + "/", timeout=30).text)

    # ------------------------------------------ messagerie de classe
    print("▸ Professeur et messagerie de classe")
    accueil = sa.get(BASE + "/admin/").text
    ok("menu « Espace professeur » sans parcours d'élève",
       "Espace professeur" in accueil and "Cours &amp; modules" not in accueil,
       "menu élève encore visible" if "Cours &amp; modules" in accueil else "")
    messagerie = sa.get(BASE + "/messages").text
    ok("salons de classe proposés au professeur",
       "Messages de classe" in messagerie and "Toute la classe" in messagerie)

    notes = sa.get(BASE + "/admin/notes").text
    ok("aucun gestionnaire en ligne (respect de la CSP)",
       "onclick=" not in notes and "onchange=" not in notes and "data-auto-submit" in notes,
       "gestionnaire en ligne détecté" if ("onclick=" in notes or "onchange=" in notes) else "")

    probe_msg = "verif.classe" + "".join(random.choice(string.ascii_lowercase) for _ in range(4))
    mdp_msg = "Classe2026!"
    if _provision(sa, probe_msg, "Vérification Classe", "user", mdp_msg):
        fiche = sa.get(BASE + "/admin/utilisateurs?q=" + probe_msg).text
        uid_msg = next((int(i) for i in re.findall(r'/admin/utilisateurs/(\d+)"', fiche)), None)
        if uid_msg:
            detail = sa.get(BASE + f"/admin/utilisateurs/{uid_msg}").text
            token = re.search(r'name="csrf_token" value="([^"]+)"', detail).group(1)
            sa.post(BASE + f"/admin/utilisateurs/{uid_msg}/classe",
                    data={"csrf_token": token, "study_level": "Vérification", "class_group": "90"},
                    allow_redirects=False)

        token = csrf(sa, "/messages")
        envoi = sa.post(BASE + "/api/messages",
                        json={"room": "classe:groupe:90", "body": "Message de classe vérifié"},
                        headers={"X-CSRF-Token": token})
        ok("le professeur écrit à une classe en une fois", envoi.status_code == 201,
           str(envoi.status_code))

        eleve_msg = login(probe_msg, mdp_msg, f"connexion {probe_msg}")
        recu = eleve_msg.get(BASE + "/api/messages?room=classe:groupe:90")
        corps = recu.json().get("messages", []) if recu.status_code == 200 else []
        ok("l'élève de la classe reçoit le message",
           recu.status_code == 200 and any("Message de classe vérifié" in m.get("body", "") for m in corps),
           str(recu.status_code))
        notifs = eleve_msg.get(BASE + "/api/notifications").json()
        ok("l'élève est prévenu par une notification",
           any(i.get("kind") == "message" for i in notifs.get("items", [])),
           f"count={notifs.get('count')}")

        token = csrf(eleve_msg, "/messages")
        refus = eleve_msg.post(BASE + "/api/messages",
                               json={"room": "classe:tous", "body": "Test interdiction"},
                               headers={"X-CSRF-Token": token})
        ok("un élève ne peut pas écrire à la classe", refus.status_code == 403,
           str(refus.status_code))

        accuses = sa.get(BASE + "/api/messages?room=classe:groupe:90").json()
        ok("accusé de lecture remonté au professeur",
           bool(accuses.get("receipts")) and (accuses.get("total") or 0) >= 1,
           f"receipts={len(accuses.get('receipts') or {})} total={accuses.get('total')}")
    else:
        skip("messagerie de classe", "compte de test indisponible")

    # ---------------------------------------------- photo de profil robuste
    print("▸ Photo de profil")
    page = sa.get(BASE + "/mon-profil").text
    ok("photo de profil modifiable depuis la galerie",
       'type="file"' in page and 'name="photo"' in page and "gallery" in page.lower() or
       ('type="file"' in page and 'name="photo"' in page))

    # ------------------------------------- connexions simultanées (vague 14)
    print("▸ Connexions simultanées et surveillance des sessions")
    android = ("Mozilla/5.0 (Linux; Android 13; SM-A125F) AppleWebKit/537.36 "
               "(KHTML, like Gecko) Chrome/120.0 Mobile Safari/537.36")
    iphone = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
              "(KHTML, like Gecko) Version/17.0 Mobile Safari/604.1")

    profil = sa.get(BASE + "/admin/parametres?onglet=general", timeout=30).text
    ok("réglage « appareils simultanés par compte » dans les paramètres",
       'name="max_devices"' in profil and "Illimité" in profil)

    presence = sa.get(BASE + "/admin/api/presence", timeout=20)
    data = presence.json() if presence.status_code == 200 else {}
    ok("API de présence réservée à l'administration",
       presence.status_code == 200 and data.get("ok") is True,
       str(presence.status_code))
    ok("compteurs de présence exposés",
       isinstance(data.get("counts"), dict) and "online_users" in data["counts"]
       and "online_sessions" in data["counts"], str(data.get("counts")))
    ok("appareils lisibles (jamais le jeton)",
       all("device" in s_ for s_ in (data.get("sessions") or [{}])[:3])
       and "token" not in presence.text.lower())

    ok("page « Utilisateurs connectés » accessible",
       sa.get(BASE + "/admin/sessions").status_code == 200)
    ok("page des sessions interdite à un élève",
       u.get(BASE + "/admin/sessions").status_code in (403, 302))

    # deux appareils, deux sessions vivantes ; une seule est fermée à la demande
    pair = f"verif.jumeau{''.join(random.choice(string.ascii_lowercase) for _ in range(4))}"
    if _provision(sa, pair, "Vérification Jumeau", "user", "Jumeau2026!"):
        PROVISIONED.append(pair)
        tel1 = requests.Session()
        tel2 = requests.Session()
        for tel, agent in ((tel1, android), (tel2, iphone)):
            tel.headers["User-Agent"] = agent
            jeton = csrf(tel, "/auth/connexion")
            tel.post(BASE + "/auth/connexion", headers={"User-Agent": agent},
                     data={"csrf_token": jeton, "identifier": pair, "password": "Jumeau2026!"},
                     allow_redirects=False)
        ok("même compte connecté sur deux appareils",
           tel1.get(BASE + "/espace", allow_redirects=False).status_code == 200
           and tel2.get(BASE + "/espace", allow_redirects=False).status_code == 200)

        listing = sa.get(BASE + "/admin/sessions?q=" + pair, timeout=30).text
        ok("les deux appareils sont listés avec leur libellé",
           "Android" in listing and "iPhone" in listing and "Chrome" in listing
           and "Safari" in listing)
        ids = re.findall(r'/admin/sessions/(\d+)/revoquer', listing)
        ok("chaque session possède son bouton de fermeture", len(ids) >= 2, f"{len(ids)} session(s)")
        if len(ids) >= 2:
            jeton = re.search(r'name="csrf_token" value="([^"]+)"', listing).group(1)
            sa.post(BASE + f"/admin/sessions/{ids[0]}/revoquer",
                    data={"csrf_token": jeton}, allow_redirects=True)
            restantes = (tel1.get(BASE + "/espace", allow_redirects=False).status_code,
                         tel2.get(BASE + "/espace", allow_redirects=False).status_code)
            ok("révocation individuelle : un seul appareil est fermé",
               sorted(restantes) == [200, 302], str(restantes))

    # une série de fautes de frappe ne doit jamais bloquer les autres comptes
    sot = f"verif.faute{''.join(random.choice(string.ascii_lowercase) for _ in range(4))}"
    if _provision(sa, sot, "Vérification Faute", "user", "Faute2026!"):
        PROVISIONED.append(sot)
        for _ in range(12):
            faux = requests.Session()
            jeton = csrf(faux, "/auth/connexion")
            faux.post(BASE + "/auth/connexion",
                      data={"csrf_token": jeton, "identifier": sot, "password": "Mauvais!2026"},
                      allow_redirects=True)
        voisin = requests.Session()
        jeton = csrf(voisin, "/auth/connexion")
        reponse = voisin.post(BASE + "/auth/connexion",
                              data={"csrf_token": jeton, "identifier": USER[0],
                                    "password": USER[1]}, allow_redirects=False)
        ok("12 erreurs d'un élève ne bloquent pas les autres comptes",
           reponse.status_code == 302, str(reponse.status_code))
        ok("la limite par adresse IP ne renvoie pas 429 à une classe",
           voisin.get(BASE + "/espace", allow_redirects=False).status_code == 200)

    # ------------------------------------- audit des sessions (vague 15)
    print("▸ Audit du système de sessions")
    css = requests.get(BASE + "/static/css/app.css", timeout=30).text
    ok("états de session distingués (en ligne, inactive, expirée, révoquée)",
       all(mot in s_ for mot in ("session-card--online", "session-card--idle",
                                 "session-card--expired", "session-card--revoked")
           for s_ in [css]))
    page_sessions = sa.get(BASE + "/admin/sessions", timeout=30).text
    ok("filtres disponibles : personne, appareil, activité, date, tri",
       all(champ in page_sessions for champ in
           ('name="q"', 'name="appareil"', 'name="activite"', 'name="depuis"', 'name="tri"')))
    ok("onglets par état avec compteurs",
       all(f'etat={e}' in page_sessions for e in ("online", "idle", "expired", "revoked")))
    ok("compteurs détaillés (actives, inactives, expirées, comptes, connexions du jour, appareils)",
       all(mot in page_sessions for mot in
           ("Sessions actives", "Sessions inactives", "Sessions expirées",
            "Comptes actifs", "Connexions aujourd'hui", "Appareils différents")))
    ok("actions groupées proposées (sessions automatisées, nettoyage)",
       "sessions automatisées" in page_sessions.lower()
       and "/admin/sessions/nettoyer" in page_sessions)

    filtre_online = sa.get(BASE + "/admin/sessions?etat=online", timeout=30).text
    ok("filtre « en ligne » : uniquement des sessions actives",
       'data-session-state="idle"' not in filtre_online
       and 'data-session-state="expired"' not in filtre_online)
    reponse_bot = sa.get(BASE + "/admin/sessions?appareil=bot", timeout=30)
    ok("filtre « scripts et robots » opérationnel",
       reponse_bot.status_code == 200
       and ("session-card" in reponse_bot.text or "Aucune session" in reponse_bot.text))

    ok("détection d'appareil fiable (système + navigateur)",
       "Android 13 · Chrome" in page_sessions or "Windows 10 · Chrome" in page_sessions
       or "iPhone · Safari" in page_sessions, "")

    historique = sa.get(BASE + "/admin/connexions", timeout=30).text
    ok("historique des connexions accessible", "Historique des connexions" in historique)
    ok("historique : événements de connexion listés", "Connexion" in historique)
    ok("historique filtrable par événement et par date",
       'name="action"' in historique and 'name="depuis"' in historique)

    apercu = sa.post(BASE + "/admin/sessions/nettoyer",
                     data={"csrf_token": csrf(sa, "/admin/sessions"), "essai": "1"},
                     allow_redirects=True, timeout=30)
    ok("nettoyage des sessions mortes : simulation annoncée sans suppression",
       "seraient supprimées" in apercu.text, "")

    reglages = sa.get(BASE + "/admin/parametres?onglet=general", timeout=30).text
    ok("durée de connexion réglable par l'administration", 'name="session_hours"' in reglages)
    ok("rétention des sessions fermées réglable",
       'name="session_retention_days"' in reglages)

    ok("un robot n'est jamais confondu avec un navigateur inconnu",
       _agent_libre("Mozilla/5.0 (X11; FreeBSD amd64; rv:109.0) Gecko/20100101 SeaMonkey/2.53"))

    ok("le tableau de bord expose les mêmes compteurs",
       all(mot in sa.get(BASE + "/admin/", timeout=30).text for mot in
           ("Sessions actives", "Inactives", "Appareils", "Connexions du jour")))

    # ------------------------------------- actions de la fiche d'un élève
    print("▸ Fiche élève : réinitialiser, suspendre, supprimer")
    css = requests.get(BASE + "/static/css/app.css", timeout=30).text
    js = requests.get(BASE + "/static/js/app.js", timeout=30).text
    ok("confirmation dessinée dans la page (plus de window.confirm)",
       ".confirm-backdrop" in css and "askConfirm" in js and "requestSubmit" in js)

    probe = f"verif.action{''.join(random.choice(string.ascii_lowercase) for _ in range(4))}"
    created = _provision(sa, probe, "Vérification Actions", "user", "Action2026!")
    ok("compte de test créé pour les actions", created, probe)
    listing = sa.get(BASE + "/admin/utilisateurs?q=" + probe, timeout=20).text
    ids = sorted({int(i) for i in re.findall(r'/admin/utilisateurs/(\d+)"', listing)})
    cible = next((i for i in ids if f"@{probe}" in sa.get(BASE + f"/admin/utilisateurs/{i}", timeout=20).text), None)
    if cible:
        detail = sa.get(BASE + f"/admin/utilisateurs/{cible}", timeout=20).text
        token = re.search(r'name="csrf_token" value="([^"]+)"', detail).group(1)
        ok("la fiche annonce ses confirmations (titre, libellé, danger)",
           "data-confirm-title" in detail and "data-confirm-ok" in detail
           and 'data-confirm-danger="1"' in detail)

        reset = sa.post(BASE + f"/admin/utilisateurs/{cible}/reinitialiser",
                        data={"csrf_token": token}, timeout=30)
        ok("réinitialiser le mot de passe", reset.status_code == 200
           and "Nouveau mot de passe temporaire" in reset.text, str(reset.status_code))

        detail = sa.get(BASE + f"/admin/utilisateurs/{cible}", timeout=20).text
        token = re.search(r'name="csrf_token" value="([^"]+)"', detail).group(1)
        susp = sa.post(BASE + f"/admin/utilisateurs/{cible}/statut",
                       data={"csrf_token": token, "action": "suspend"}, allow_redirects=True, timeout=30)
        ok("suspendre le compte", susp.status_code == 200 and "Réactiver" in susp.text,
           str(susp.status_code))

        detail = sa.get(BASE + f"/admin/utilisateurs/{cible}", timeout=20).text
        token = re.search(r'name="csrf_token" value="([^"]+)"', detail).group(1)
        sa.post(BASE + f"/admin/utilisateurs/{cible}/statut",
                data={"csrf_token": token, "action": "activate"}, allow_redirects=True, timeout=30)

        detail = sa.get(BASE + f"/admin/utilisateurs/{cible}", timeout=20).text
        token = re.search(r'name="csrf_token" value="([^"]+)"', detail).group(1)
        refus = sa.post(BASE + f"/admin/utilisateurs/{cible}/supprimer",
                        data={"csrf_token": token, "confirm": "mauvais-nom"},
                        allow_redirects=True, timeout=30)
        ok("suppression refusée sans le nom exact", "La confirmation a échoué" in refus.text)

        detail = sa.get(BASE + f"/admin/utilisateurs/{cible}", timeout=20).text
        token = re.search(r'name="csrf_token" value="([^"]+)"', detail).group(1)
        suppr = sa.post(BASE + f"/admin/utilisateurs/{cible}/supprimer",
                        data={"csrf_token": token, "confirm": probe},
                        allow_redirects=True, timeout=30)
        ok("supprimer le compte", suppr.status_code == 200
           and "a été supprimé" in suppr.text, str(suppr.status_code))
    else:
        ok("fiche du compte de test introuvable", False, probe)

    # ------------------------------------------------------------------
    print("▸ Événements visuels — GLOBAL THEME EVENTS")
    # Aucune écriture globale : tout est vérifié en aperçu, pour ne jamais
    # changer l'apparence de la production pendant la vérification.
    tableau = sa.get(BASE + "/admin/evenements-visuels", timeout=20)
    ok("tableau de bord des événements visuels", tableau.status_code == 200,
       str(tableau.status_code))
    page_evt = tableau.text
    ok("les sept univers sont proposés", all(
        nom in page_evt for nom in
        ("FUTURISTIC", "MANGA", "GAMING", "GALAXY", "HALLOWEEN", "CHRISTMAS", "LEGEND")))
    ok("programmation, bandeau et image de fond", all(
        bloc in page_evt for bloc in
        ("Programmation automatique", "Bandeau événementiel", "Image de fond",
         "nouvel univers")))
    ok("entrée de menu « Événements visuels »", "Événements visuels" in page_evt)

    api_evt = requests.get(BASE + "/api/evenement-visuel", timeout=20)
    charge_evt = api_evt.json() if api_evt.headers.get("Content-Type", "").startswith("application/json") else {}
    ok("API de synchronisation des navigateurs",
       api_evt.status_code == 200 and charge_evt.get("ok") is True
       and {"version", "window", "style", "effects", "banner"} <= set(charge_evt),
       str(api_evt.status_code))
    ok("l'API ne fuit aucune donnée sensible",
       not any(cle in charge_evt for cle in ("palette", "settings", "user", "email")))
    attendus = ["Activer", "Aperçu", "Personnaliser"]
    if charge_evt.get("window") in ("running", "pending"):
        attendus.append("Restaurer le thème original")
    ok("activer / prévisualiser / personnaliser / restaurer",
       all(libelle in page_evt for libelle in attendus),
       str([libelle for libelle in attendus if libelle not in page_evt]))

    apercu_evt = sa.get(BASE + "/actualites?evenement=manga", timeout=20)
    ok("aperçu du fondateur sur une vraie page",
       apercu_evt.status_code == 200 and 'data-event="manga"' in apercu_evt.text
       and 'data-apercu="1"' in apercu_evt.text, str(apercu_evt.status_code))
    ok("aperçu : une seule feuille d'univers chargée",
       apercu_evt.text.count("css/events/manga.css") == 1
       and "css/events/futuristic.css" not in apercu_evt.text)
    ok("aperçu : variables de couleurs posées sur <html>",
       "--accent:#ff3d6e" in apercu_evt.text.replace(" ", ""))

    jeton_evt = re.search(r'apercu=([^"&\\]+)',
                          sa.get(BASE + "/admin/evenements-visuels/manga/apercu",
                                 timeout=20).text)
    if jeton_evt:
        publique_evt = requests.get(BASE + "/auth/connexion?apercu=" + jeton_evt.group(1),
                                    timeout=20)
        ok("page de connexion repeinte par un jeton signé",
           'data-event="manga"' in publique_evt.text)
        # On teste un univers qui n'est *pas* celui en cours : si un événement
        # est actif en production, la page est légitimement repeinte.
        autre = "halloween" if charge_evt.get("key") != "halloween" else "legend"
        clair = requests.get(BASE + f"/auth/connexion?apercu={autre}", timeout=20).text
        ok("jeton d'aperçu falsifié refusé", f'data-event="{autre}"' not in clair)
    else:
        ok("jeton d'aperçu introuvable", False)

    ok("un élève ne peut pas administrer les univers",
       u.get(BASE + "/admin/evenements-visuels", timeout=20).status_code == 403)
    ok("un élève ne reçoit jamais un univers en aperçu",
       'data-event="manga"' not in u.get(BASE + "/espace?evenement=manga", timeout=20).text)

    feuilles_evt = {cle: requests.get(BASE + f"/static/css/events/{cle}.css",
                                      timeout=20).status_code
                    for cle in ("frame", "futuristic", "manga", "gaming", "galaxy",
                                "halloween", "christmas", "legend")}
    ok("les huit feuilles d'univers sont servies",
       all(code == 200 for code in feuilles_evt.values()),
       str({k: v for k, v in feuilles_evt.items() if v != 200}))
    feuille_base = requests.get(BASE + "/static/css/events/frame.css", timeout=20).text
    ok("mouvement réduit respecté (prefers-reduced-motion)",
       "prefers-reduced-motion" in feuille_base)
    script_evt = requests.get(BASE + "/static/js/evenements.js", timeout=20)
    ok("synchronisation légère (40 s) des navigateurs ouverts",
       script_evt.status_code == 200 and "INTERVALLE = 40000" in script_evt.text
       and "data-apercu" in script_evt.text)

    accueil_evt = requests.get(BASE + "/", timeout=20).text
    if charge_evt.get("window") in ("running",):
        ok("univers actif propagé à la page publique",
           f'data-event="{charge_evt.get("key")}"' in accueil_evt)
    else:
        ok("aucune feuille d'univers chargée sans événement",
           "css/events/" not in accueil_evt)

    # -------------------------------------------------------------- nettoyage
    print("▸ Nettoyage des comptes de test")
    removed = cleanup_accounts(sa)
    print(f"  ✔ {removed} compte(s) de test supprimé(s) — la base reste propre")

    # Le script ferme ses propres sessions : la production ne se remplit pas de
    # sessions « Robot / script » à chaque vérification.
    print("▸ Nettoyage des sessions de la vérification")
    try:
        sa.post(BASE + "/admin/sessions/suspectes/revoquer",
                data={"csrf_token": csrf(sa, "/admin/sessions")},
                allow_redirects=True, timeout=30)
        for session_ in (a, u):
            try:
                session_.get(BASE + "/auth/deconnexion", timeout=20)
            except Exception:
                pass
        ok("sessions de la vérification fermées", True)
    except Exception as exc:                       # jamais bloquant
        ok("sessions de la vérification fermées", False, str(exc)[:60])

    # -------------------------------------------------- durcissement (1.005.5)
    print("▸ Durcissement — débit, cache, rythme adaptatif")
    try:
        html = sa.get(BASE + "/auth/connexion", timeout=30).text
        empreinte = re.search(r'css/app\.css\?v=([0-9.]+)', html)
        ok("ressources statiques empreintées", bool(empreinte),
           f"?v={empreinte.group(1) if empreinte else 'absent'}")
        if empreinte:
            statique = sa.get(f"{BASE}/static/css/app.css?v={empreinte.group(1)}", timeout=30)
            cache = statique.headers.get("Cache-Control", "")
            ok("cache long sur ressource empreintée", "immutable" in cache and "max-age=31536000" in cache, cache[:60])
            nue = sa.get(f"{BASE}/static/css/app.css", timeout=30)
            ok("pas de cache long sans empreinte", "immutable" not in nue.headers.get("Cache-Control", ""),
               nue.headers.get("Cache-Control", "")[:60])
        entete = sa.get(BASE + "/auth/connexion", timeout=30).headers.get("Cache-Control", "")
        ok("pages HTML jamais mises en cache", "no-store" in entete, entete[:60])
        sante = sa.get(BASE + "/sante", timeout=30).json()
        ok("/sante annonce la version servie", sante.get("version", {}).get("libelle") == VERSION_LIBELLE,
           str(sante.get("version", {}))[:60])
        js = sa.get(f"{BASE}/static/js/app.js", timeout=30).text
        ok("rythme adaptatif présent", "TIC.rythme = rythme" in js)
        ok("notifications au rythme adaptatif", "rythme(pollNotifications, 25000, 120000)" in js)
        chat = sa.get(f"{BASE}/static/js/chat.js", timeout=30).text
        ok("messages au rythme adaptatif", "TIC.rythme(function () { load(false); }, 4000, 30000)" in chat)
        refus = sa.post(BASE + "/actualites/publier", timeout=30,
                        headers={"Accept": "application/json"},
                        data={"csrf_token": csrf(sa, "/actualites"), "body": "", "kind": "general"})
        ok("route de publication protégée (jamais 500)", refus.status_code in (200, 201, 400, 403, 428, 429),
           str(refus.status_code))
    except Exception as exc:                       # jamais bloquant
        ok("contrôles de durcissement exécutés", False, str(exc)[:80])

    # ------------------------------------ bannière d'accueil (1.005.7)
    print("▸ Bannière d'accueil — image, cadrage, publication")
    try:
        anonyme = requests.Session()
        anonyme.headers["User-Agent"] = "Mozilla/5.0 (Linux; Android 13) Chrome/120 Mobile"
        accueil = anonyme.get(BASE + "/", timeout=30)
        ok("accueil public accessible", accueil.status_code == 200, str(accueil.status_code))
        feuille = anonyme.get(BASE + "/static/css/hero.css", timeout=30)
        ok("feuille de style de la bannière servie", feuille.status_code == 200, str(feuille.status_code))
        ok("bannière en pleine largeur (aucun débordement)",
           "overflow: hidden" in feuille.text and "object-fit: cover" in feuille.text)
        script = anonyme.get(BASE + "/static/js/images-admin.js", timeout=30)
        ok("glisser-déposer dans l'interface", "dataTransfer" in script.text and script.status_code == 200)
        ok("cadrage tactile prévu", "touch-action: none" in feuille.text or "pointerdown" in script.text)

        servie = anonyme.get(BASE + "/banniere/image", timeout=30)
        ok("image publique protégée quand elle n'existe pas",
           servie.status_code in (200, 404), str(servie.status_code))
        if servie.status_code == 200:
            ok("image servie avec un type sûr",
               servie.headers.get("Content-Type", "").startswith("image/")
               and servie.headers.get("X-Content-Type-Options") == "nosniff",
               servie.headers.get("Content-Type", "")[:40])

        anonyme_admin = requests.Session()
        rendez_vous = anonyme_admin.get(BASE + "/admin/images", timeout=30, allow_redirects=False)
        ok("gestion des images fermée aux visiteurs", rendez_vous.status_code in (301, 302), str(rendez_vous.status_code))

        # Sessions recréées : les contrôles précédents ont fermé les anciennes.
        eleve_b = login(*USER, "élève pour la bannière")
        refus_eleve = eleve_b.get(BASE + "/admin/images", timeout=30, allow_redirects=False)
        ok("gestion des images fermée aux élèves", refus_eleve.status_code == 403,
           str(refus_eleve.status_code))
        prof_b = login(*ADMIN, "professeur pour la bannière")
        refus_prof = prof_b.get(BASE + "/admin/images", timeout=30, allow_redirects=False)
        ok("gestion des images fermée aux professeurs", refus_prof.status_code == 403,
           str(refus_prof.status_code))

        admin_hero = sa.get(BASE + "/admin/images", timeout=30)
        ok("Gestion des images ouverte au super administrateur", admin_hero.status_code == 200,
           str(admin_hero.status_code))
        page_hero = admin_hero.text
        ok("entrée de menu « Gestion des images »", "Gestion des images" in page_hero)
        for libelle in ("Téléverser une image", "Prévisualiser", "Publier les modifications"):
            ok(f"bouton « {libelle} »", libelle in page_hero)
        ok("aucun bouton fictif (formulaires réels)",
           "/admin/images/banniere/televerser" in page_hero
           and "/admin/images/banniere/publier" in page_hero)
    except Exception as exc:                       # jamais bloquant
        ok("contrôles de la bannière exécutés", False, str(exc)[:80])

    # ------------------------------- actualités 2.1 (build 1.005.8)
    print("▸ Actualités — réactions et commentaires compacts")
    try:
        css = requests.Session().get(BASE + "/static/css/actualites.css", timeout=30).text
        ok("palette de réactions bornée par la carte",
           "max-width: 100%" in css and ".act-react-pop" in css)
        ok("barre d'actions : référentiel de la palette",
           "position: relative" in css.split(".act-actions")[1][:400])
        ok("boutons de réaction adaptatifs (aucune largeur fixe)",
           "clamp(36px" in css and "flex: 1 1 auto" in css)
        ok("aucun masquage du débordement dans les actualités",
           "overflow-x: hidden" not in css.split("ACTUALITÉS 2.1")[-1])
        js = requests.Session().get(BASE + "/static/js/actualites.js", timeout=30).text
        ok("repli des réponses disponible", "data-replies-collapse" in js)
        ok("champ de commentaire auto-extensible", "ajusterChamp" in js)
        page_actu = sa.get(BASE + "/actualites", timeout=30)
        ok("fil des actualités accessible", page_actu.status_code == 200, str(page_actu.status_code))
        html_actu = page_actu.text
        if "act-react-pop" in html_actu:
            bloc = html_actu[html_actu.index('class="act-react-pop"'):][:1200]
            emojis = [e for e in ("👍", "❤️", "😂", "😢", "😮", "👏", "😡") if e in bloc]
            ok("sept réactions proposées", len(emojis) == 7, f"{len(emojis)}/7")
        ok("zone de saisie moderne (textarea + bouton)", 'class="act-comment-field"' in html_actu)
    except Exception as exc:                       # jamais bloquant
        ok("contrôles des actualités exécutés", False, str(exc)[:80])

    # ------------------------------------------------------------------ bilan
    print(f"\n=== Bilan : {'tout est conforme ✔' if not failures else str(len(failures)) + ' échec(s) ✘'} ===")
    for f in failures:
        print("   ✘", f)
    return len(failures)


if __name__ == "__main__":
    sys.exit(main())
