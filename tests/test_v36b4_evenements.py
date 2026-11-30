# -*- coding: utf-8 -*-
"""V3.6 build 1.005.4 — ÉVÉNEMENTS VISUELS (GLOBAL THEME EVENTS).

Mission du 1er novembre 2026 :

> « Le Super Administrateur transforme temporairement l'apparence de TOUTE la
>   plateforme en activant un univers graphique, visible par tous. Ce n'est pas
>   un calendrier d'événements classique. Ne pas créer un système indépendant
>   qui entre en conflit avec le site ; ne jamais perdre les paramètres
>   graphiques d'origine ; ne pas charger les illustrations des thèmes inactifs ;
>   sécurité vérifiée côté backend ; fonctionnement réel, pas une maquette. »

Cette suite vérifie le **serveur** : catalogue des univers, activation globale,
programmation par l'horloge du serveur, personnalisation, images en base,
restauration du design d'origine, permissions (élève / professeur / fondateur)
et propagation à tous les gabarits — y compris l'interface d'examen isolée.
L'apparence elle-même (comparaison pixel, mobile, animation) est couverte par
la recette Playwright décrite dans `docs/V3.6-EVENEMENTS-VISUELS.md`.
"""
from __future__ import annotations

import datetime as dt
import io
import re
import struct
import zlib

import pytest

from app import create_app
from app import visual_events as ve
from app.extensions import db
from app.models import (
    Exercise, Module, Notification, Option, Question, ROLE_ADMIN, ROLE_SUPER_ADMIN,
    ROLE_USER, STATUS_ACTIVE, Setting, User, VisualAsset, VisualTheme,
)

CSRF = "X-CSRF-Token"
CLES = ("futuristic", "manga", "gaming", "galaxy", "halloween", "christmas", "legend")


# ---------------------------------------------------------------------------
# Fixtures et outils
# ---------------------------------------------------------------------------
@pytest.fixture()
def app():
    application = create_app("testing")
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


@pytest.fixture(autouse=True)
def _limiteur_vide():
    from app.security.core import limiter
    limiter._events.clear()
    yield
    limiter._events.clear()


def _user(app, username, role=ROLE_USER):
    with app.app_context():
        u = User(username=username, full_name=username.title(), role=role,
                 status=STATUS_ACTIVE, must_change_password=False,
                 study_level="Terminale", class_group=1)
        u.set_password("MotDePasse2026!")
        db.session.add(u)
        db.session.commit()
        return u.id


def _csrf(client):
    client.get("/auth/connexion")
    with client.session_transaction() as sess:
        return sess.get("csrf_token")


def _login(client, identifiant):
    return client.post("/auth/connexion", data={
        "csrf_token": _csrf(client), "identifier": identifiant,
        "password": "MotDePasse2026!",
    }, follow_redirects=False)


def _png(couleur=(255, 61, 110), cote=8) -> bytes:
    """Petit PNG valide, fabriqué à la main (aucune dépendance)."""
    brut = b"".join(b"\x00" + bytes(couleur) * cote for _ in range(cote))

    def bloc(nom, contenu):
        return (struct.pack(">I", len(contenu)) + nom + contenu
                + struct.pack(">I", zlib.crc32(nom + contenu) & 0xFFFFFFFF))

    return (b"\x89PNG\r\n\x1a\n"
            + bloc(b"IHDR", struct.pack(">IIBBBBB", cote, cote, 8, 2, 0, 0, 0))
            + bloc(b"IDAT", zlib.compress(brut))
            + bloc(b"IEND", b""))


def _html(client, chemin="/"):
    reponse = client.get(chemin)
    assert reponse.status_code == 200, (chemin, reponse.status_code)
    return reponse.get_data(as_text=True)


def _html_balise(html: str) -> str:
    """La balise <html> seule : c'est elle qui porte le thème."""
    debut = html.find("<html")
    assert debut >= 0, html[:200]
    return html[debut:html.find(">", debut) + 1]


# ---------------------------------------------------------------------------
# 1 à 5. Catalogue, état par défaut, activation globale, API, permissions
# ---------------------------------------------------------------------------
def test_01_les_sept_univers_sont_installes(app):
    with app.app_context():
        cles = [t.key for t in VisualTheme.query.order_by(VisualTheme.sort_order).all()]
        assert cles == list(CLES)
        assert all(t.is_builtin for t in VisualTheme.query.all())
        # Idempotence : un second démarrage ne duplique rien.
        ve.ensure_themes()
        assert VisualTheme.query.count() == 7
        manga = ve.get_theme("manga")
        for jeton in ("bg", "surface_solid", "accent", "accent_2", "text",
                      "grad", "ambient", "sidebar_bg", "font", "radius", "on_accent"):
            assert manga["palette"].get(jeton), jeton


def test_02_aucun_evenement_par_defaut(app):
    html = _html(app.test_client(), "/")
    assert 'data-event=""' in _html_balise(html) or "data-event=" not in _html_balise(html)
    assert "css/events/" not in html            # aucune feuille d'univers inactif
    with app.app_context():
        charge = ve.payload()
        assert charge["ok"] is True and charge["key"] == "" and charge["window"] == "off"


def test_03_activation_globale_par_le_fondateur(app):
    fondateur = _user(app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    _user(app, "miora")
    client = app.test_client()
    _login(client, "Aupairworld Mada")
    reponse = client.post("/admin/evenements-visuels/activer",
                          data={"csrf_token": _csrf(client), "key": "manga"})
    assert reponse.status_code in (302, 303)

    # Le visiteur non connecté voit lui aussi l'univers : c'est global.
    anonyme = app.test_client()
    html = _html(anonyme, "/")
    balise = _html_balise(html)
    assert 'data-event="manga"' in balise
    assert "--accent:#ff3d6e" in balise.replace(" ", "")
    assert "css/events/frame.css" in html
    assert "css/events/manga.css" in html
    assert len(re.findall(r"css/events/([a-z]+)\.css", html)) == 2      # frame + manga
    assert "event-banner" in html and "MANGA" in html.upper()

    with app.app_context():
        assert ve.state()["key"] == "manga" and ve.state()["window"] == "running"
        assert ve.resolve()["key"] == "manga"


def test_04_api_de_synchronisation(app):
    client = app.test_client()
    avant = client.get("/api/evenement-visuel").get_json()
    with app.app_context():
        ve.activate("galaxy")
        apres_version = ve.state()["version"]
    assert apres_version > avant["version"]

    reponse = client.get("/api/evenement-visuel")
    assert reponse.status_code == 200
    charge = reponse.get_json()
    assert charge["key"] == "galaxy" and charge["ok"] is True
    assert set(("style", "effects", "banner", "window", "version")) <= set(charge)
    assert reponse.headers["Cache-Control"].startswith("no-store")

    inchange = client.get(f"/api/evenement-visuel?v={apres_version}").get_json()
    assert inchange["unchanged"] is True
    perime = client.get(f"/api/evenement-visuel?v={avant['version']}").get_json()
    assert perime["unchanged"] is False


def test_05_eleve_et_professeur_ne_peuvent_rien_administer(app):
    _user(app, "miora")
    _user(app, "profo", ROLE_ADMIN)
    for identifiant in ("miora", "profo"):
        client = app.test_client()
        _login(client, identifiant)
        token = _csrf(client)
        assert client.get("/admin/evenements-visuels").status_code == 403
        assert client.get("/admin/evenements-visuels/manga/personnaliser").status_code == 403
        assert client.get("/admin/evenements-visuels/manga/apercu").status_code == 403
        for chemin, donnees in (
            ("/admin/evenements-visuels/activer", {"key": "manga"}),
            ("/admin/evenements-visuels/desactiver", {}),
            ("/admin/evenements-visuels/bandeau", {"enabled": "1", "title": "pirate"}),
            ("/admin/evenements-visuels/fond/supprimer", {}),
            ("/admin/evenements-visuels/manga/supprimer", {}),
            ("/admin/evenements-visuels/manga/disponibilite", {"enabled": "0"}),
        ):
            r = client.post(chemin, data={"csrf_token": token, **donnees})
            assert r.status_code == 403, chemin
    with app.app_context():
        assert ve.state()["key"] == ""            # rien n'a bougé
        assert all(t.is_enabled for t in VisualTheme.query.all())


def test_06_csrf_obligatoire(app):
    _user(app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    client = app.test_client()
    _login(client, "Aupairworld Mada")
    reponse = client.post("/admin/evenements-visuels/activer", data={"key": "manga"})
    assert reponse.status_code == 400
    with app.app_context():
        assert ve.state()["key"] == ""


# ---------------------------------------------------------------------------
# 7 à 9. Restauration, programmation, fuseau horaire
# ---------------------------------------------------------------------------
def test_07_restauration_sans_perdre_les_parametres(app):
    _user(app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    client = app.test_client()
    _login(client, "Aupairworld Mada")
    token = _csrf(client)
    client.post("/admin/evenements-visuels/activer", data={"csrf_token": token, "key": "halloween"})
    client.post("/admin/evenements-visuels/halloween/personnaliser", data={
        "csrf_token": token, "accent": "#ff8800", "radius": "premium", "shadow": "marque",
    })
    client.post("/admin/evenements-visuels/desactiver", data={"csrf_token": token})

    anonyme = app.test_client()
    html = _html(anonyme, "/")
    assert "css/events/" not in html
    assert "event-banner" not in html
    with app.app_context():
        theme = ve.get_theme("halloween")
        assert theme["palette"]["accent"] == "#ff8800"      # réglage conservé
        assert ve.resolve() is None
        # Le design d'origine n'a pas été touché : les jetons par défaut existent.
        racine = open("app/static/css/app.css", encoding="utf-8").read()
        assert ":root, [data-theme=\"dark\"]" in racine
        assert "--sidebar-bg" in racine and "--ambient" in racine


def test_08_programmation_par_horloge_serveur(app):
    client = app.test_client()          # visiteur anonyme : page d'accueil publique
    maintenant = ve.utcnow()
    with app.app_context():
        # Fenêtre future : rien ne s'applique.
        ve.schedule(maintenant + dt.timedelta(hours=2), maintenant + dt.timedelta(hours=5), "galaxy")
        assert ve.state()["window"] == "pending"
        assert ve.resolve() is None
        # Fenêtre en cours.
        ve.schedule(maintenant - dt.timedelta(hours=1), maintenant + dt.timedelta(hours=1))
        assert ve.state()["window"] == "running"
        assert ve.resolve()["key"] == "galaxy"
    assert 'data-event="galaxy"' in _html_balise(_html(client, "/"))
    with app.app_context():
        # Fenêtre finie : retour automatique au design d'origine.
        ve.schedule(maintenant - dt.timedelta(hours=5), maintenant - dt.timedelta(minutes=1))
        assert ve.state()["window"] == "expired"
        assert ve.resolve() is None
    assert "css/events/" not in _html(app.test_client(), "/")


def test_09_conversion_du_fuseau_de_madagascar(app):
    with app.app_context():
        debut = ve.local_to_utc("2026-11-10T08:00")
        assert debut == dt.datetime(2026, 11, 10, 5, 0)          # UTC+3
        assert ve.utc_to_local_input(debut) == "2026-11-10T08:00"
        assert ve.local_to_utc("") is None
        assert ve.local_to_utc("pas une date") is None


# ---------------------------------------------------------------------------
# 10 à 13. Bandeau, fond global, images, sécurité des téléversements
# ---------------------------------------------------------------------------
def test_10_bandeau_personnalise_et_desactivable(app):
    client = app.test_client()
    with app.app_context():
        ve.activate("legend")
        ve.set_banner(True, "TIC MASTER — LEGEND MODE", "Le meilleur des élèves")
    html = _html(client, "/")
    assert "LEGEND MODE" in html and "Le meilleur des élèves" in html
    with app.app_context():
        ve.set_banner(False)
    assert "event-banner" not in _html(client, "/")


def test_10b_le_bandeau_suit_le_changement_d_univers(app):
    """Un texte écrit pour MANGA ne doit pas s'afficher en GALAXY MODE."""
    client = app.test_client()
    with app.app_context():
        ve.activate("manga")
        ve.set_banner(True, "TIC MASTER — MANGA MODE ACTIVÉ", "Bienvenue au club manga")
        ve.activate("galaxy")
    html = _html(client, "/")
    assert "MANGA MODE" not in html
    assert "GALAXY MODE" in html                    # bandeau par défaut du nouvel univers
    with app.app_context():
        assert ve.state()["banner_title"] == ""
        ve.set_banner(True, "TEXTE DU FONDATEUR", "gardé")
        ve.activate("galaxy")                       # même univers : rien n'est effacé
        assert ve.state()["banner_title"] == "TEXTE DU FONDATEUR"


def test_11_image_de_fond_globale_appliquee_a_tous_les_univers(app):
    client = app.test_client()
    with app.app_context():
        ve.put_asset("global", _png(), "image/png", "fond.png")
        ve.set_global_background("global", 40)
        ve.activate("manga")
        html = _html(client, "/")
    assert "--evt-bg:url(" in html
    assert "--evt-bg-opacity:0.40" in html
    assert "/evenements-visuels/asset/global" in html
    with app.app_context():
        ve.activate("gaming")                    # le même fond suit l'autre univers
        assert "--evt-bg:url(" in _html(client, "/")
        assert ve.summary()["has_global_background"] is True


def test_12_une_image_de_theme_est_servie_depuis_la_base(app):
    with app.app_context():
        ve.put_asset("manga:bg", _png(), "image/png", "manga.png")
    reponse = app.test_client().get("/evenements-visuels/asset/manga:bg")
    assert reponse.status_code == 200
    assert reponse.headers["Content-Type"] == "image/png"
    assert reponse.data.startswith(b"\x89PNG")
    assert "immutable" in reponse.headers["Cache-Control"]
    assert reponse.headers["X-Content-Type-Options"] == "nosniff"
    assert app.test_client().get("/evenements-visuels/asset/inconnu").status_code == 404


def test_13_televersements_verifies_cote_serveur(app):
    _user(app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    client = app.test_client()
    _login(client, "Aupairworld Mada")
    token = _csrf(client)

    faux = client.post("/admin/evenements-visuels/manga/image",
                       data={"csrf_token": token, "role": "bg",
                             "image": (io.BytesIO(b"<script>alert(1)</script>"), "x.png")},
                       content_type="multipart/form-data", follow_redirects=True)
    assert "pas une image valide" in faux.get_data(as_text=True)

    lourd = client.post("/admin/evenements-visuels/manga/image",
                        data={"csrf_token": token, "role": "bg",
                              "image": (io.BytesIO(_png() + b"0" * (3 * 1024 * 1024)), "g.png")},
                        content_type="multipart/form-data", follow_redirects=True)
    assert "trop lourde" in lourd.get_data(as_text=True)

    bon = client.post("/admin/evenements-visuels/manga/image",
                      data={"csrf_token": token, "role": "bg",
                            "image": (io.BytesIO(_png()), "ok.png")},
                      content_type="multipart/form-data", follow_redirects=True)
    assert "Image de fond du thème enregistrée" in bon.get_data(as_text=True)
    with app.app_context():
        assert VisualAsset.query.filter_by(slot="manga:bg").count() == 1


# ---------------------------------------------------------------------------
# 14 à 16. Personnalisation, validation, catalogue évolutif
# ---------------------------------------------------------------------------
def test_14_personnalisation_complete(app):
    with app.app_context():
        erreurs = ve.apply_customization("futuristic", {
            "accent": "#00e5ff", "accent_2": "#a855f7", "grad_start": "#0ea5e9",
            "bg": "#020a14", "text": "#eaf6ff", "on_accent": "#001018",
            "font": "technique", "radius": "premium", "shadow": "marque",
            "background_opacity": "55", "motion": "0",
        })
        assert erreurs == []
        theme = ve.get_theme("futuristic")
        assert theme["palette"]["accent"] == "#00e5ff"
        assert theme["palette"]["bg"] == "#020a14"
        assert "monospace" in theme["palette"]["font"]
        assert theme["palette"]["radius"] == "26px"
        assert theme["options"]["shadow"] == 1.45
        assert theme["options"]["motion"] is False
        assert theme["options"]["background_opacity"] == 55

    client = app.test_client()
    with app.app_context():
        ve.activate("futuristic")
    balise = _html_balise(_html(client, "/"))
    assert 'data-event="futuristic"' in balise
    assert "--accent:#00e5ff" in balise.replace(" ", "")
    assert 'data-evt-motion="off"' in balise          # animations coupées = respect du choix


def test_15_valeurs_invalides_refusees(app):
    with app.app_context():
        erreurs = ve.apply_customization("manga", {"accent": "javascript:alert(1)"})
        assert erreurs and "couleur valide" in erreurs[0]
        assert ve.get_theme("manga")["palette"]["accent"] != "javascript:alert(1)"
        # Une image de fond dégradée ne peut pas sortir de la feuille de style.
        assert ve._safe_gradient("url(javascript:alert(1))", "#fff") == "#fff"


def test_16_catalogue_evolutif_et_protection_des_univers_livres(app):
    with app.app_context():
        ligne = ve.create_theme("ocean", "OCEAN MODE", "🌊", "Vagues", "", dict(ve.CUSTOM_BASE))
        assert ligne.key == "ocean"
        assert ve.get_theme("ocean")["name"] == "OCEAN MODE"
        assert ve.delete_theme("ocean") is True
        assert ve.get_theme("ocean") is None
        assert ve.delete_theme("manga") is False       # univers livré : protégé

    _user(app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    client = app.test_client()
    _login(client, "Aupairworld Mada")
    token = _csrf(client)
    cree = client.post("/admin/evenements-visuels/nouveau", data={
        "csrf_token": token, "name": "AURORE", "emoji": "🌅",
        "accent": "#fb7185", "accent_2": "#fdba74", "bg": "#1b0d12",
    }, follow_redirects=True)
    assert "AURORE" in cree.get_data(as_text=True)

    # Un univers retiré du catalogue ne peut plus être activé.
    client.post("/admin/evenements-visuels/manga/disponibilite",
                data={"csrf_token": token, "enabled": "0"})
    refus = client.post("/admin/evenements-visuels/activer",
                        data={"csrf_token": token, "key": "manga"},
                        follow_redirects=True)
    assert "retiré du catalogue" in refus.get_data(as_text=True)
    with app.app_context():
        assert ve.get_theme("manga", include_disabled=False) is None


# ---------------------------------------------------------------------------
# 17 à 21. Aperçu réel, jetons signés, propagation aux 3 gabarits
# ---------------------------------------------------------------------------
def test_17_apercu_reserve_au_fondateur(app):
    _user(app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    _user(app, "miora")
    eleve = app.test_client()
    _login(eleve, "miora")
    assert 'data-event="galaxy"' not in _html_balise(_html(app.test_client(), "/?evenement=galaxy"))

    patron = app.test_client()
    _login(patron, "Aupairworld Mada")
    html = _html(patron, "/actualites?evenement=galaxy")
    balise = _html_balise(html)
    assert 'data-event="galaxy"' in balise
    assert 'data-apercu="1"' in balise
    assert "event-banner" not in html               # pas de bandeau dans l'aperçu
    with app.app_context():
        assert ve.state()["key"] == ""              # l'essai n'écrit rien en base


def test_18_jeton_d_apercu_pour_la_page_de_connexion(app):
    _user(app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    with app.test_request_context("/admin/evenements-visuels/manga/apercu"):
        jeton = ve.sign_preview("manga")
        assert ve.read_preview(jeton) == "manga"
    anonyme = app.test_client()
    html = anonyme.get(f"/auth/connexion?apercu={jeton}").get_data(as_text=True)
    assert 'data-event="manga"' in _html_balise(html)
    assert 'data-apercu="1"' in html
    # Jeton falsifié ou nom de thème mis en clair : ignoré.
    assert "data-event" not in _html_balise(
        anonyme.get("/auth/connexion?apercu=manga").get_data(as_text=True))
    assert ve.read_preview("eyJrIjoibWFuZ2EifQ.faux.signature") == ""


def test_19_propagation_aux_gabarits_principal_et_public(app):
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    with app.app_context():
        ve.activate("christmas")
    page_privee = _html(client, "/espace")
    assert "js/evenements.js" in page_privee and "evt-layer" in page_privee
    page_connexion = app.test_client().get("/auth/connexion").get_data(as_text=True)
    assert 'data-event="christmas"' in _html_balise(page_connexion)
    assert "css/events/christmas.css" in page_connexion
    assert "event-banner" in page_connexion


def test_20_l_interface_d_examen_recoit_le_theme(app):
    _user(app, "miora")
    with app.app_context():
        module = Module(title="Sécurité", slug="securite", summary="", status="published")
        db.session.add(module)
        db.session.flush()
        examen = Exercise(module_id=module.id, title="Examen T1", kind="exam",
                          term="T1", duration_minutes=30, max_tab_violations=1,
                          published=True)
        db.session.add(examen)
        db.session.flush()
        question = Question(exercise_id=examen.id, text="Question ?", points=1)
        db.session.add(question)
        db.session.flush()
        db.session.add(Option(question_id=question.id, text="Bonne", is_correct=True))
        db.session.add(Option(question_id=question.id, text="Mauvaise", is_correct=False))
        db.session.commit()
        examen_id = examen.id
        ve.activate("galaxy")

    client = app.test_client()
    _login(client, "miora")
    client.post(f"/examens/{examen_id}/commencer", data={"csrf_token": _csrf(client)})
    from app.models import Attempt
    with app.app_context():
        tentative = Attempt.query.order_by(Attempt.id.desc()).first()
        assert tentative is not None
        tentative_id = tentative.id
    html = client.get(f"/examens/passer/{tentative_id}").get_data(as_text=True)
    assert 'data-event="galaxy"' in _html_balise(html)
    assert "css/events/frame.css" in html
    assert "css/events/galaxy.css" in html
    # L'examen ne reçoit pas la synchronisation : on ne perturbe pas une épreuve.
    assert "js/evenements.js" not in html


def test_21_une_seule_feuille_d_effets_chargee(app):
    client = app.test_client()
    for cle in CLES:
        with app.app_context():
            ve.activate(cle)
        html = _html(client, "/")
        feuilles = re.findall(r"css/events/([a-z]+)\.css", html)
        assert feuilles == ["frame", cle], (cle, feuilles)
        assert (_html_balise(html)).count("css/events") == 0
    with app.app_context():
        for cle in CLES:
            theme = ve.get_theme(cle)
            chemin = "app/static/css/" + theme["effects"]
            assert theme["effects"].endswith(f"{cle}.css"), theme["effects"]
            assert __import__("os").path.exists(chemin), chemin


# ---------------------------------------------------------------------------
# 22 à 24. Informations aux utilisateurs, performance, accessibilité
# ---------------------------------------------------------------------------
def test_22_tous_les_comptes_actifs_sont_prevenus(app):
    _user(app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    _user(app, "miora")
    _user(app, "soa")
    _user(app, "inactif")
    with app.app_context():
        dormant = User.query.filter_by(username="inactif").first()
        dormant.status = "suspended"
        db.session.commit()

    client = app.test_client()
    _login(client, "Aupairworld Mada")
    client.post("/admin/evenements-visuels/activer",
                data={"csrf_token": _csrf(client), "key": "gaming"})
    with app.app_context():
        recues = Notification.query.filter(
            Notification.dedupe_key.like("evenement:gaming:%")).all()
        destinataires = {n.user_id for n in recues}
        miora = User.query.filter_by(username="miora").first().id
        soa = User.query.filter_by(username="soa").first().id
        dormant_id = User.query.filter_by(username="inactif").first().id
        assert miora in destinataires and soa in destinataires
        assert dormant_id not in destinataires        # un compte suspendu n'est pas réveillé
        assert all("GAMING" in n.title.upper() for n in recues)


def test_23_performance_et_mouvement_reduit(app):
    feuille = open("app/static/css/events/frame.css", encoding="utf-8").read()
    assert "prefers-reduced-motion" in feuille
    assert 'html[data-evt-motion="off"]' in feuille
    assert "will-change" not in feuille          # pas de mémoire GPU gaspillée sur Android
    taille = sum(len(open(f"app/static/css/events/{c}.css", "rb").read()) for c in CLES)
    assert taille < 60_000, taille                # illustrations légères
    js = open("app/static/js/evenements.js", encoding="utf-8").read()
    assert "INTERVALLE = 40000" in js             # une requête toutes les 40 s, pas plus
    assert "visibilitychange" in js and "data-apercu" in js


def test_24_la_preference_clair_sombre_ne_peut_pas_annuler_l_evenement(app):
    css = open("app/static/css/app.css", encoding="utf-8").read()
    assert '[data-theme="light"]:not([data-event])' in css
    assert re.search(r'\[data-theme="light"\]\s*\.sidebar', css) is None
    feutre = open("app/static/css/events/frame.css", encoding="utf-8").read()
    assert 'html[data-event] .auth-wrap--center' in feutre
    with app.app_context():
        style = ve.style_vars(ve.get_theme("halloween"))
        assert "--bg:" in style and "--accent:" in style
        assert "!important" not in style
