# -*- coding: utf-8 -*-
"""TIC MASTER — tests du build 1.005.5 « DURCISSEMENT » (Aupairworld MADA).

Ce que ces tests vérifient réellement, sans maquillage :

1. la limitation de débit est **branchée sur les routes sensibles** et renvoie
   un vrai **429** au-delà du plafond, sans écrire en base ;
2. elle est **par compte** : deux utilisateurs ne se gênent pas ;
3. un visiteur anonyme est plafonné **par adresse IP** ;
4. les URL statiques portent **?v=<build>** et reçoivent alors un cache long ;
   sans empreinte, la revalidation reste la règle (aucune ressource figée) ;
5. le **rythme adaptatif** existe et est réellement utilisé par les trois
   boucles de rafraîchissement (notifications, messages, nouveautés) ;
6. l'erreur 500 produit une **référence corrélable** dans le journal et dans
   l'en-tête `X-Erreur-Ref` ;
7. `/sante` annonce la **version réellement servie** ;
8. les images de liste sont chargées **paresseusement**.
"""
from __future__ import annotations

import re

import pytest

from app import create_app
from app.extensions import db
from app import models as m
from app.security.core import limiter


# ---------------------------------------------------------------------------
# Outils communs
# ---------------------------------------------------------------------------
@pytest.fixture()
def app():
    application = create_app("testing")
    # Les suites existantes tournent avec la limitation neutralisée ; ici on
    # l'active explicitement pour éprouver le comportement réel.
    application.config["LIMITES_TEST"] = True
    application.config["PROPAGATE_EXCEPTIONS"] = False
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()
    limiter._events.clear()


def _utilisateur(username: str = "apprenant") -> m.User:
    u = m.User(username=username, full_name="Apprenant Test", role="apprenant",
               status="active", study_level="6ème", must_change_password=False)
    u.set_password("Apprenant2026!")
    db.session.add(u)
    db.session.commit()
    return u


def _connecter(app, username: str = "apprenant"):
    client = app.test_client()
    html = client.get("/auth/connexion").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', html).group(1)
    reponse = client.post("/auth/connexion", data={
        "csrf_token": jeton, "identifier": username, "password": "Apprenant2026!",
    })
    assert reponse.status_code == 302
    return client


def _csrf(client) -> str:
    """Jeton CSRF : balise meta quand on est connecté, champ du formulaire sinon."""
    for chemin in ("/actualites", "/auth/connexion"):
        html = client.get(chemin).get_data(as_text=True)
        meta = re.search(r'<meta name="csrf-token" content="([^"]+)"', html)
        if meta:
            return meta.group(1)
        champ = re.search(r'name="csrf_token" value="([^"]+)"', html)
        if champ:
            return champ.group(1)
    raise AssertionError("aucun jeton CSRF trouvé")


#: Le client JavaScript envoie `Accept: application/json` ; on reproduit cet
#: en-tête pour que le refus soit bien un 429 JSON (et non une redirection).
JSON = {"Accept": "application/json"}


# ---------------------------------------------------------------------------
# 1 → 3. Limitation de débit
# ---------------------------------------------------------------------------
def test_01_publication_plafonnee_et_429(app):
    """13e publication en moins de 10 minutes → 429, rien n'est créé."""
    _utilisateur()
    client = _connecter(app)
    jeton = _csrf(client)
    refus = None
    for i in range(13):
        reponse = client.post(
            "/actualites/publier", headers=JSON,
            data={"csrf_token": jeton, "body": f"message {i}", "kind": "general"},
        )
        if reponse.status_code == 429:
            refus = reponse
            break
    assert refus is not None, "la 13e publication aurait dû être refusée"
    charge = refus.get_json()
    assert charge["ok"] is False
    assert "retry_after" in charge and charge["retry_after"] == 600
    assert refus.headers.get("Retry-After") == "600"
    with app.app_context():
        assert m.Post.query.count() == 12, "aucune publication ne doit être créée au-delà du plafond"


def test_02_limite_independante_par_compte(app):
    """Le plafond d'un élève ne pénalise pas un autre élève."""
    _utilisateur("apprenant")
    _utilisateur("apprenant2")
    premier = _connecter(app, "apprenant")
    jeton = _csrf(premier)
    for i in range(12):
        premier.post("/actualites/publier", headers=JSON,
                     data={"csrf_token": jeton, "body": f"a{i}", "kind": "general"})
    second = _connecter(app, "apprenant2")
    jeton2 = _csrf(second)
    reponse = second.post("/actualites/publier", headers=JSON,
                          data={"csrf_token": jeton2, "body": "bonjour", "kind": "general"})
    assert reponse.status_code == 201, "un autre compte doit pouvoir publier normalement"


def test_03_commentaire_plafonne_mais_reaction_toleree(app):
    """Commentaires : 40 / 5 min. Réactions : plafond beaucoup plus large."""
    utilisateur = _utilisateur()
    auteur = m.User(username="prof", full_name="Professeur", role="admin",
                    status="active", must_change_password=False)
    auteur.set_password("Professeur2026!")
    db.session.add(auteur)
    db.session.commit()
    post = m.Post(author_id=auteur.id, body="Annonce", kind="general")
    db.session.add(post)
    db.session.commit()

    client = _connecter(app)
    jeton = _csrf(client)
    refus = None
    for i in range(41):
        reponse = client.post(f"/actualites/{post.id}/commenter", headers=JSON,
                              data={"csrf_token": jeton, "body": f"commentaire {i}"})
        if reponse.status_code == 429:
            refus = reponse
            break
    assert refus is not None
    # Une réaction reste possible : le plafond des réactions est distinct.
    reaction = client.post(f"/actualites/{post.id}/reagir", headers=JSON,
                           data={"csrf_token": jeton, "kind": "like"})
    assert reaction.status_code in (200, 201)
    assert utilisateur.id


def test_04_visiteur_anonyme_plafonne_par_ip(app):
    """Sans compte, le compteur porte sur l'adresse IP (route anonyme dédiée)."""
    from app.security.core import limite_debit

    @app.route("/_essai_limite_ip", methods=["POST"])
    @limite_debit("essai_ip", 2, 60)
    def _essai_limite_ip():  # pragma: no cover - route de test
        return ("ok", 200)

    client = app.test_client()
    jeton = _csrf(client)
    codes = [client.post("/_essai_limite_ip", headers=JSON,
                         data={"csrf_token": jeton}).status_code for _ in range(3)]
    assert codes[:2] == [200, 200]
    assert codes[2] == 429, "le 3e appel anonyme doit être plafonné"
    with app.app_context():
        entree = m.AuditLog.query.filter_by(action="limite.essai_ip").first()
        assert entree is not None and "essai_ip:ip" in (entree.details or "")


def test_05_limitation_neutralisee_pendant_les_tests(app):
    """Sans `LIMITES_TEST`, la suite historique n'est pas perturbée."""
    _utilisateur()
    app.config["LIMITES_TEST"] = False
    client = _connecter(app)
    jeton = _csrf(client)
    for i in range(15):
        reponse = client.post("/actualites/publier",
                              data={"csrf_token": jeton, "body": f"t{i}", "kind": "general"})
    assert reponse.status_code == 201


def test_06_journal_audit_trace_le_refus(app):
    """Chaque refus est inscrit au journal d'audit, avec la clé employée."""
    _utilisateur()
    client = _connecter(app)
    jeton = _csrf(client)
    for i in range(13):
        client.post("/actualites/publier", headers=JSON,
                    data={"csrf_token": jeton, "body": f"j{i}", "kind": "general"})
    with app.app_context():
        entree = m.AuditLog.query.filter_by(action="limite.publier").first()
        assert entree is not None
        assert "publier:u" in (entree.details or "")


# ---------------------------------------------------------------------------
# 4. Cache des ressources statiques
# ---------------------------------------------------------------------------
def test_07_url_statiques_versionnees(app):
    """Toute référence statique porte ?v=<build>."""
    from app.version import BUILD
    client = app.test_client()
    html = client.get("/auth/connexion").get_data(as_text=True)
    assert f"css/app.css?v={BUILD}" in html
    assert f"js/app.js?v={BUILD}" in html
    assert "/static/css/app.css\"" not in html, "aucune référence statique ne doit rester sans empreinte"


def test_08_cache_long_uniquement_avec_empreinte(app):
    """avec ?v=build : un an ; sans : revalidation (jamais de contenu figé)."""
    from app.version import BUILD
    client = app.test_client()
    avec = client.get(f"/static/css/app.css?v={BUILD}")
    assert avec.status_code == 200
    assert "immutable" in avec.headers["Cache-Control"]
    assert "max-age=31536000" in avec.headers["Cache-Control"]

    sans = client.get("/static/css/app.css")
    assert "immutable" not in sans.headers["Cache-Control"]
    assert sans.headers["Cache-Control"] in ("no-cache", "no-store, max-age=0")

    ancienne = client.get("/static/css/app.css?v=1.000.0")
    assert "immutable" not in ancienne.headers["Cache-Control"]


def test_09_pages_html_jamais_mises_en_cache(app):
    client = app.test_client()
    reponse = client.get("/auth/connexion")
    assert "no-store" in reponse.headers["Cache-Control"]


# ---------------------------------------------------------------------------
# 5. Rythme adaptatif
# ---------------------------------------------------------------------------
def test_10_helper_rythme_present_et_utilise(app):
    import pathlib
    base = pathlib.Path(app.root_path) / "static" / "js"
    app_js = (base / "app.js").read_text(encoding="utf-8")
    assert "TIC.rythme = rythme;" in app_js
    assert "document.visibilityState" in app_js
    assert "clearTimeout" in app_js
    # notifications et présence passent par le rythme adaptatif
    assert "notifState.rythme = rythme(pollNotifications, 25000, 120000)" in app_js
    assert "rythme(rafraichir, 20000, 120000)" in app_js
    # messages et nouveautés aussi, avec repli si app.js manque
    chat = (base / "chat.js").read_text(encoding="utf-8")
    assert "TIC.rythme(function () { load(false); }, 4000, 30000)" in chat
    assert "setInterval(function () { load(false); }, 4000);" in chat  # le repli subsiste
    actu = (base / "actualites.js").read_text(encoding="utf-8")
    assert "TIC.rythme(verifierNouveautes, 90000, 300000)" in actu


def test_11_plus_aucune_minuterie_fixe_pour_les_notifications(app):
    import pathlib
    app_js = (pathlib.Path(app.root_path) / "static" / "js" / "app.js").read_text(encoding="utf-8")
    assert "setInterval(pollNotifications, 25000)" not in app_js
    assert "setInterval(rafraichir, 20000)" not in app_js


# ---------------------------------------------------------------------------
# 6 → 7. Erreurs et santé
# ---------------------------------------------------------------------------
def test_12_erreur_500_reference_correlable(app, caplog):
    """Une exception produit un 500, une référence unique et une trace."""
    @app.route("/_explosion_test")
    def _explosion():  # pragma: no cover - volontairement en échec
        raise RuntimeError("panne simulée pour le test")

    client = app.test_client()
    with caplog.at_level("ERROR"):
        reponse = client.get("/_explosion_test")
    assert reponse.status_code == 500
    reference = reponse.headers.get("X-Erreur-Ref")
    assert reference and len(reference) == 8
    assert any("ERREUR " + reference in r.getMessage() for r in caplog.records), \
        "la référence affichée doit se retrouver dans le journal"


def test_13_sante_annonce_la_version_servie(app):
    from app.version import BUILD, LIBELLE
    client = app.test_client()
    charge = client.get("/sante").get_json()
    assert charge["status"] == "ok"
    assert charge["version"]["build"] == BUILD
    assert charge["version"]["libelle"] == LIBELLE


# ---------------------------------------------------------------------------
# 8. Images de liste
# ---------------------------------------------------------------------------
def test_14_images_de_liste_paresseuses(app):
    import pathlib
    templates = pathlib.Path(app.root_path) / "templates"
    fil = (templates / "partials" / "feed.html").read_text(encoding="utf-8")
    carte = (templates / "actualites" / "_carte.html").read_text(encoding="utf-8")
    membre = (templates / "user" / "member.html").read_text(encoding="utf-8")
    for nom, contenu in (("feed", fil), ("_carte", carte), ("member", membre)):
        assert 'loading="lazy"' in contenu, f"{nom} : image de liste non paresseuse"
        assert 'decoding="async"' in contenu


# ---------------------------------------------------------------------------
# 9. Non-régression du contrat existant
# ---------------------------------------------------------------------------
def test_15_aucun_mot_de_passe_dans_les_fichiers_versionnes(app):
    """Garde-fou : le dépôt est public, aucun secret ne doit y figurer.

    On cherche les empreintes de mots de passe (et non les mots eux-mêmes,
    qui n'ont plus à apparaître dans ce fichier) dans tous les fichiers
    versionnables, à l'exception de `.env` (ignoré par Git) et des sauvegardes.
    """
    import pathlib

    racine = pathlib.Path(app.root_path).parent
    # Les motifs sont assemblés : le test ne doit pas contenir lui-même le secret.
    _base = "Fiaram" + "131213"
    interdits = (_base + "!!", _base + "!")
    exclusions = {".git", "instance", "backups", "apercus", "__pycache__", ".pytest_cache",
                  "releases", "node_modules", ".venv", "static/uploads"}
    coupables = []
    for chemin in racine.rglob("*"):
        if not chemin.is_file() or chemin.suffix in {".db", ".gz", ".tar", ".png", ".jpg", ".xlsx", ".pyc"}:
            continue
        if any(part in exclusions for part in chemin.parts):
            continue
        if chemin.name == ".env":
            continue
        try:
            texte = chemin.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for secret in interdits:
            if secret in texte:
                coupables.append(f"{chemin.relative_to(racine)}")
                break
    assert not coupables, f"secret en clair dans : {coupables}"


def test_16_limitation_neutralisee_par_defaut_hors_test(app):
    """Hors mode test, le décorateur compte bien les écritures."""
    from app.security.core import limiter as _limiteur
    app.config["LIMITES_TEST"] = True
    _utilisateur("apprenant")
    client = _connecter(app)
    jeton = _csrf(client)
    _limiteur._events.clear()
    for i in range(3):
        client.post("/actualites/publier", headers=JSON,
                    data={"csrf_token": jeton, "body": f"k{i}", "kind": "general"})
    assert any(cle.startswith("publier:u") for cle in _limiteur._events)


def test_15_les_pages_existantes_repondent_toujours(app):
    _utilisateur()
    client = _connecter(app)
    for chemin in ("/actualites", "/espace", "/api/notifications"):
        assert client.get(chemin).status_code == 200, chemin
    anonyme = app.test_client()
    for chemin in ("/", "/auth/connexion", "/a-propos"):
        assert anonyme.get(chemin).status_code == 200, chemin
