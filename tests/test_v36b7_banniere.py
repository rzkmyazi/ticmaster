# -*- coding: utf-8 -*-
"""TIC MASTER — bannière d'accueil (build 1.005.7) · Aupairworld MADA.

Ces tests exercent le chemin complet, avec de **vraies images PNG** générées
octet par octet (aucune maquette, aucune donnée factice) :

    téléverser → brouillon → publier → page d'accueil → remplacer → restaurer

Ils vérifient aussi ce que la sécurité impose : refus d'un fichier qui n'est
pas une image malgré son extension, refus au-delà de la taille limite, accès
réservé au super administrateur, contenu servi depuis la base et jamais mis en
cache quand il s'agit d'un brouillon.
"""
from __future__ import annotations

import re
import struct
import zlib

import pytest

from app import create_app, hero
from app.extensions import db
from app import models as m


# ---------------------------------------------------------------------------
# Outils
# ---------------------------------------------------------------------------
@pytest.fixture()
def app():
    application = create_app("testing")
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


def png(largeur: int = 600, hauteur: int = 300, teinte: int = 40) -> bytes:
    """Fabrique un PNG valide (bandes verticales) sans aucune bibliothèque."""
    rangees = []
    for _ in range(hauteur):
        ligne = bytearray([0])                      # filtre « None »
        for x in range(largeur):
            ligne += bytes(((x * 255) // max(1, largeur), teinte, 255 - teinte))
        rangees.append(bytes(ligne))
    brut = zlib.compress(b"".join(rangees), 6)

    def bloc(nom: bytes, donnees: bytes) -> bytes:
        return (struct.pack(">I", len(donnees)) + nom + donnees
                + struct.pack(">I", zlib.crc32(nom + donnees) & 0xFFFFFFFF))

    entete = struct.pack(">IIBBBBB", largeur, hauteur, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + bloc(b"IHDR", entete)
            + bloc(b"IDAT", brut) + bloc(b"IEND", b""))


def compte(username: str, role: str = "super_admin") -> m.User:
    u = m.User(username=username, full_name=username, role=role, status="active",
               study_level="Terminale", must_change_password=False)
    u.set_password("MotDePasse2026!")
    db.session.add(u)
    db.session.commit()
    return u


def connecter(app, username: str, role: str = "super_admin"):
    compte(username, role)
    client = app.test_client()
    html = client.get("/auth/connexion").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', html).group(1)
    reponse = client.post("/auth/connexion", data={
        "csrf_token": jeton, "identifier": username, "password": "MotDePasse2026!"})
    assert reponse.status_code == 302
    return client


def jeton(client) -> str:
    html = client.get("/admin/images").get_data(as_text=True)
    return re.search(r'name="csrf_token" value="([^"]+)"', html).group(1)


def televerser(client, contenu: bytes, nom: str = "photo.png", alt: str = "",
               donnees_sup: dict | None = None):
    charge = {"csrf_token": jeton(client), "alt": alt}
    charge.update(donnees_sup or {})
    return client.post("/admin/images/banniere/televerser",
                       data={"image": (__import__("io").BytesIO(contenu), nom), **charge},
                       content_type="multipart/form-data", follow_redirects=True)


def accueil(client) -> str:
    return client.get("/").get_data(as_text=True)


# ---------------------------------------------------------------------------
# 1. Permissions
# ---------------------------------------------------------------------------
def test_01_reserve_au_super_administrateur(app):
    anonyme = app.test_client()
    assert anonyme.get("/admin/images").status_code == 302, "visiteur non connecté → connexion"

    professeur = connecter(app, "prof1", role="admin")
    assert professeur.get("/admin/images").status_code == 403, "un professeur n'a aucun accès"

    eleve = connecter(app, "eleve1", role="user")
    assert eleve.get("/admin/images").status_code == 403

    # … et les actions d'écriture sont refusées de la même façon côté serveur
    assert professeur.post("/admin/images/banniere/publier",
                           data={"csrf_token": jeton_public(professeur)}).status_code == 403


def jeton_public(client) -> str:
    html = client.get("/actualites").get_data(as_text=True) if client.get("/actualites").status_code == 200 else ""
    cherche = re.search(r'<meta name="csrf-token" content="([^"]+)"', html)
    if cherche:
        return cherche.group(1)
    html = client.get("/auth/connexion").get_data(as_text=True)
    return re.search(r'name="csrf_token" value="([^"]+)"', html).group(1)


def test_02_apercu_et_image_brouillon_inaccessibles_au_public(app):
    root = connecter(app, "Aupairworld Mada")
    televerser(root, png())
    image = hero.image_brouillon()
    assert image is not None

    anonyme = app.test_client()
    assert anonyme.get(f"/admin/images/banniere/apercu-image/{image.id}").status_code == 302
    assert anonyme.get("/admin/images/banniere/apercu").status_code == 302

    autre = connecter(app, "prof2", role="admin")
    assert autre.get(f"/admin/images/banniere/apercu-image/{image.id}").status_code == 403


# ---------------------------------------------------------------------------
# 2. Téléversement : contrôle réel du fichier
# ---------------------------------------------------------------------------
def test_03_televersement_cree_un_brouillon_sans_toucher_au_site(app):
    client = connecter(app, "Aupairworld Mada")
    avant = accueil(client)

    reponse = televerser(client, png(800, 400), alt="Élèves en salle informatique")
    assert reponse.status_code == 200

    brouillon = hero.image_brouillon()
    assert brouillon is not None
    assert brouillon.status == "draft"
    assert brouillon.width == 800 and brouillon.height == 400
    assert brouillon.alt == "Élèves en salle informatique"
    assert brouillon.created_by == "Aupairworld Mada"
    # Aucune bannière sur la page publique tant que rien n'est publié
    assert "hero-banner" not in accueil(client)
    assert "hero-banner" not in avant


def test_04_fichier_non_image_refuse_malgre_son_extension(app):
    client = connecter(app, "Aupairworld Mada")
    faux = b"<?php system($_GET['c']); ?>" + b"A" * 200
    reponse = televerser(client, faux, nom="banniere.png")
    assert reponse.status_code == 200
    assert hero.image_brouillon() is None
    assert hero.image_courante() is None
    assert "pas une image valide" in reponse.get_data(as_text=True)


def test_05_taille_maximale_refusee(app, monkeypatch):
    client = connecter(app, "Aupairworld Mada")
    monkeypatch.setattr(hero, "TAILLE_MAX_OCTETS", 1024)
    reponse = televerser(client, png(400, 200))     # bien plus de 1 Ko
    assert "trop lourde" in reponse.get_data(as_text=True).lower()
    assert hero.image_brouillon() is None


def test_06_image_identique_non_dupliquee(app):
    client = connecter(app, "Aupairworld Mada")
    contenu = png(500, 250)
    televerser(client, contenu)
    client.post("/admin/images/banniere/publier", data={"csrf_token": jeton(client)},
                follow_redirects=True)
    reponse = televerser(client, contenu)
    assert "déjà la bannière en ligne" in reponse.get_data(as_text=True)
    assert m.HeroImage.query.count() == 1


# ---------------------------------------------------------------------------
# 3. Publication et affichage public
# ---------------------------------------------------------------------------
def test_07_publication_affiche_la_banniere_sur_l_accueil(app):
    client = connecter(app, "Aupairworld Mada")
    televerser(client, png(1200, 500), alt="Élèves en salle informatique")
    client.post("/admin/images/banniere/reglages", data={
        "csrf_token": jeton(client), "enabled": "1",
        "title": "Apprenez les TIC autrement",
        "subtitle": "Cours, exercices et évaluations",
        "button_label": "Découvrir", "button_url": "/decouvrir",
        "text_color": "#ffffff", "text_position": "center", "overlay": "gradient",
        "height": "460", "height_mobile": "300",
    }, follow_redirects=True)
    client.post("/admin/images/banniere/publier", data={"csrf_token": jeton(client)},
                follow_redirects=True)

    assert hero.image_courante() is not None
    assert hero.image_brouillon() is None

    # Un visiteur non connecté voit la bannière
    anonyme = app.test_client()
    page = anonyme.get("/decouvrir").get_data(as_text=True)
    assert 'class="hero-banner hero-banner--gradient"' in page
    assert "Apprenez les TIC autrement" in page
    assert "Cours, exercices et évaluations" in page
    assert 'href="/decouvrir"' in page
    assert "/banniere/image?v=" in page
    assert "--hero-h: 460px" in page and "--hero-h-mobile: 300px" in page
    assert 'alt="Élèves en salle informatique"' in page
    # La bannière arrive après l'en-tête et avant le contenu principal
    assert page.index("public-header") < page.index("hero-banner") < page.index("public-main")


def test_08_image_servie_depuis_la_base_avec_cache_long(app):
    client = connecter(app, "Aupairworld Mada")
    contenu = png(900, 300)
    televerser(client, contenu)
    client.post("/admin/images/banniere/reglages", data={"csrf_token": jeton(client), "enabled": "1"},
                follow_redirects=True)
    client.post("/admin/images/banniere/publier", data={"csrf_token": jeton(client)},
                follow_redirects=True)

    anonyme = app.test_client()
    reponse = anonyme.get("/banniere/image?v=1-1")
    assert reponse.status_code == 200
    assert reponse.headers["Content-Type"].startswith("image/")
    assert "immutable" in reponse.headers["Cache-Control"]
    assert reponse.headers["X-Content-Type-Options"] == "nosniff"
    assert reponse.headers.get("ETag")

    # Requête conditionnelle : 304 sans retéléchargement
    conditionnelle = anonyme.get("/banniere/image?v=1-1",
                                 headers={"If-None-Match": reponse.headers["ETag"]})
    assert conditionnelle.status_code == 304

    # Sans empreinte de version : revalidation, jamais de contenu figé
    nue = anonyme.get("/banniere/image")
    assert "immutable" not in nue.headers["Cache-Control"]


def test_09_banniere_desactivee_ne_charge_aucune_image(app):
    client = connecter(app, "Aupairworld Mada")
    televerser(client, png())
    client.post("/admin/images/banniere/reglages",
                data={"csrf_token": jeton(client)}, follow_redirects=True)   # enabled absent
    client.post("/admin/images/banniere/publier", data={"csrf_token": jeton(client)},
                follow_redirects=True)

    page = app.test_client().get("/").get_data(as_text=True)
    assert "hero-banner" not in page
    assert "/banniere/image" not in page, "aucune requête d'image ne doit être émise si la bannière est coupée"


# ---------------------------------------------------------------------------
# 4. Remplacement, restauration, suppression
# ---------------------------------------------------------------------------
def test_10_remplacement_preserve_l_image_precedente(app):
    client = connecter(app, "Aupairworld Mada")
    televerser(client, png(600, 300, teinte=40))
    client.post("/admin/images/banniere/reglages", data={"csrf_token": jeton(client), "enabled": "1"},
                follow_redirects=True)
    client.post("/admin/images/banniere/publier", data={"csrf_token": jeton(client)},
                follow_redirects=True)
    premiere = hero.image_courante()

    televerser(client, png(600, 300, teinte=200))
    client.post("/admin/images/banniere/publier", data={"csrf_token": jeton(client)},
                follow_redirects=True)
    seconde = hero.image_courante()

    assert seconde.id != premiere.id
    db.session.refresh(premiere)
    assert premiere.status == "archive", "l'ancienne image est conservée, pas supprimée"
    assert [im.id for im in hero.archives()] == [premiere.id]


def test_11_restauration_remet_l_ancienne_image_en_ligne(app):
    client = connecter(app, "Aupairworld Mada")
    televerser(client, png(600, 300, teinte=10))
    client.post("/admin/images/banniere/reglages", data={"csrf_token": jeton(client), "enabled": "1"},
                follow_redirects=True)
    client.post("/admin/images/banniere/publier", data={"csrf_token": jeton(client)}, follow_redirects=True)
    ancienne = hero.image_courante()

    televerser(client, png(600, 300, teinte=120))
    client.post("/admin/images/banniere/publier", data={"csrf_token": jeton(client)}, follow_redirects=True)

    client.post(f"/admin/images/banniere/restaurer/{ancienne.id}",
                data={"csrf_token": jeton(client)}, follow_redirects=True)
    assert hero.image_courante().id == ancienne.id
    assert hero.reglages()["version"] >= 3, "chaque publication incrémente la version (cache)"


def test_12_suppression_protege_l_image_en_ligne(app):
    client = connecter(app, "Aupairworld Mada")
    televerser(client, png(600, 300, teinte=10))
    client.post("/admin/images/banniere/publier", data={"csrf_token": jeton(client)}, follow_redirects=True)
    courante = hero.image_courante()

    reponse = client.post(f"/admin/images/banniere/supprimer/{courante.id}",
                          data={"csrf_token": jeton(client)}, follow_redirects=True)
    assert "archivées" in reponse.get_data(as_text=True)
    assert hero.image_courante() is not None, "l'image en ligne ne doit jamais disparaître"


# ---------------------------------------------------------------------------
# 5. Réglages : validation
# ---------------------------------------------------------------------------
def test_13_reglages_invalides_corriges_et_signales(app):
    client = connecter(app, "Aupairworld Mada")
    reponse = client.post("/admin/images/banniere/reglages", data={
        "csrf_token": jeton(client), "enabled": "1",
        "text_color": "rouge",                       # invalide
        "button_url": "javascript:alert(1)",         # refusé
        "button_label": "Cliquez",
        "text_position": "n-importe-quoi",
        "overlay": "inconnu",
        "height": "99999", "height_mobile": "10",
    }, follow_redirects=True)
    texte = reponse.get_data(as_text=True)
    assert "Couleur de texte invalide" in texte
    assert "lien du bouton" in texte.lower()

    parametres = hero.reglages(brouillon=True)
    assert parametres["text_color"] == "#ffffff"
    assert parametres["button_url"] == ""
    assert parametres["text_position"] == "left"
    assert parametres["overlay"] == "gradient"
    assert parametres["height"] == hero.HAUTEUR_MAX
    assert parametres["height_mobile"] == hero.HAUTEUR_MIN


def test_14_cadrage_ordinateur_et_mobile_enregistres_separement(app):
    client = connecter(app, "Aupairworld Mada")
    televerser(client, png(800, 400))
    client.post("/admin/images/banniere/reglages", data={
        "csrf_token": jeton(client), "enabled": "1",
        "focus_x": "30", "focus_y": "70", "zoom": "150",
        "focus_x_mobile": "80", "focus_y_mobile": "20", "zoom_mobile": "200",
    }, follow_redirects=True)
    client.post("/admin/images/banniere/publier", data={"csrf_token": jeton(client)}, follow_redirects=True)

    image = hero.image_courante()
    assert (image.focus_x, image.focus_y, image.zoom) == (30, 70, 150)
    assert (image.focus_x_mobile, image.focus_y_mobile, image.zoom_mobile) == (80, 20, 200)

    page = app.test_client().get("/decouvrir").get_data(as_text=True)
    assert "--hero-fx: 30%" in page and "--hero-fy: 70%" in page
    assert "--hero-fx-m: 80%" in page and "--hero-fy-m: 20%" in page


# ---------------------------------------------------------------------------
# 6. Aperçu du brouillon
# ---------------------------------------------------------------------------
def test_15_apercu_montre_le_brouillon_sans_le_publier(app):
    client = connecter(app, "Aupairworld Mada")
    televerser(client, png(600, 300, teinte=10))
    client.post("/admin/images/banniere/reglages", data={"csrf_token": jeton(client), "enabled": "1"},
                follow_redirects=True)
    client.post("/admin/images/banniere/publier", data={"csrf_token": jeton(client)}, follow_redirects=True)
    publiee = hero.image_courante()

    televerser(client, png(600, 300, teinte=240))     # nouveau brouillon
    apercu = client.get("/admin/images/banniere/apercu").get_data(as_text=True)
    assert "Aperçu du brouillon" in apercu
    assert f"/admin/images/banniere/apercu-image/{hero.image_brouillon().id}" in apercu

    # … et la page publique n'a pas changé
    public = app.test_client().get("/decouvrir").get_data(as_text=True)
    assert f"/banniere/image?" in public
    assert "Aperçu du brouillon" not in public
    assert hero.image_courante().id == publiee.id


# ---------------------------------------------------------------------------
# 7. Optimisation (facultative : Pillow peut être absent de l'hébergeur)
# ---------------------------------------------------------------------------
def test_16_optimisation_transparente_selon_pillow(app):
    contenu = png(2400, 900)                      # au-delà de la largeur maximale
    octets, mime, largeur, hauteur = hero.optimiser(contenu)
    assert mime in ("image/png", "image/webp", "image/jpeg")
    if hero.pillow_disponible():
        assert largeur <= hero.LARGEUR_MAX, "l'image est réduite avant stockage"
        assert len(octets) < len(contenu) or len(octets) <= len(contenu) * 1.1
    else:
        assert octets == contenu, "sans Pillow, l'image d'origine est conservée intacte"
        assert (largeur, hauteur) == (2400, 900), "les dimensions sont lues dans l'en-tête"


def test_17_dimensions_lues_sans_pillow(app):
    for largeur, hauteur in ((320, 180), (1200, 600)):
        assert hero.dimensions(png(largeur, hauteur)) == (largeur, hauteur)


# ---------------------------------------------------------------------------
# 8. Le reste du site n'est pas touché
# ---------------------------------------------------------------------------
def test_18_aucune_regression_sur_les_pages_publiques(app):
    client = connecter(app, "Aupairworld Mada")
    anonyme = app.test_client()
    for chemin in ("/", "/decouvrir", "/a-propos", "/auth/connexion"):
        assert anonyme.get(chemin).status_code == 200, chemin
    # le super administrateur n'a pas d'espace élève : il est redirigé vers le sien
    for chemin in ("/actualites", "/admin/", "/admin/images"):
        assert client.get(chemin).status_code == 200, chemin
    # la feuille de la bannière est bien servie, et versionnée
    page = anonyme.get("/decouvrir").get_data(as_text=True)
    assert "css/hero.css?v=" in page

# ---------------------------------------------------------------------------
# 9. Interface du fondateur : réellement utilisable
# ---------------------------------------------------------------------------
def test_19_interface_admin_complete_et_utilisable_sur_telephone(app):
    client = connecter(app, "Aupairworld Mada")
    vide = client.get("/admin/images")
    assert vide.status_code == 200
    page = vide.get_data(as_text=True)
    for libelle in ("Téléverser une image", "Glissez une photo ici", "Aucune bannière"):
        assert libelle in page, libelle

    televerser(client, png(900, 400), alt="Test")
    page = client.get("/admin/images").get_data(as_text=True)
    for libelle in ("Publier les modifications", "Prévisualiser", "Images précédentes",
                    "data-img-stage", "Ordinateur", "Téléphone",
                    "Aperçu du brouillon", "Enregistrer les réglages",
                    "img-upload-form", "images-admin.js"):
        assert libelle in page, libelle
    # Les zones tactiles et le glissement au doigt sont prévus par la feuille dédiée
    css = client.get("/static/css/images-admin.css").get_data(as_text=True)
    assert "touch-action: none" in css
    assert "min-height: 40px" in css or "min-height:44px" in css


def test_20_premier_televersement_active_la_banniere(app):
    client = connecter(app, "Aupairworld Mada")
    assert hero.reglages()["enabled"] is False
    assert hero.jamais_configuree() is True
    televerser(client, png())
    assert hero.reglages(brouillon=True)["enabled"] is True, "le fondateur doit voir un résultat immédiat"
    assert hero.reglages()["enabled"] is False, "… sans rien publier pour autant"
    assert "hero-banner" not in app.test_client().get("/").get_data(as_text=True)

    # Un second téléversement ne réactive pas une bannière volontairement coupée
    client.post("/admin/images/banniere/reglages", data={"csrf_token": jeton(client)}, follow_redirects=True)
    assert hero.reglages(brouillon=True)["enabled"] is False
    televerser(client, png(640, 320, teinte=90))
    assert hero.reglages(brouillon=True)["enabled"] is False, "le choix du fondateur est respecté"


def test_21_aucun_debordement_horizontal_dans_le_gabarit(app):
    client = connecter(app, "Aupairworld Mada")
    televerser(client, png(2200, 900), alt="Grande image")
    client.post("/admin/images/banniere/reglages", data={
        "csrf_token": jeton(client), "enabled": "1", "title": "Titre très long " * 6,
        "overlay": "gradient", "height": "900", "height_mobile": "900",
    }, follow_redirects=True)
    client.post("/admin/images/banniere/publier", data={"csrf_token": jeton(client)}, follow_redirects=True)

    page = app.test_client().get("/decouvrir").get_data(as_text=True)
    css = app.test_client().get("/static/css/hero.css").get_data(as_text=True)
    # L'image ne peut pas dépasser son cadre, et le bloc est rogné
    assert "width: 100%;" in css and "object-fit: cover;" in css
    assert "overflow: hidden;" in css
    assert "min-height: 220px" in css
    # Aucune largeur fixe en pixels susceptible de dépasser un écran de 360 px
    assert not re.search(r"\.hero-[a-z-]+\s*\{[^}]*?(?<!max-)width:\s*\d{4,}px", css)

def test_22_fonctionne_aussi_sans_pillow(app, monkeypatch):
    """L'hébergeur peut ne pas fournir Pillow : rien ne doit casser."""
    import sys
    monkeypatch.setitem(sys.modules, "PIL", None)          # simule l'absence réelle
    monkeypatch.setattr(hero, "pillow_disponible", lambda: False)
    assert hero.optimiser(png(300, 150))[0] == png(300, 150), "sans Pillow, aucune modification"
    client = connecter(app, "Aupairworld Mada")
    contenu = png(1600, 700)
    televerser(client, contenu, alt="Sans Pillow")
    image = hero.image_brouillon()
    assert image is not None
    assert image.data == contenu, "l'original est conservé intact, sans perte de qualité"
    assert (image.width, image.height) == (1600, 700)
    client.post("/admin/images/banniere/publier", data={"csrf_token": jeton(client)}, follow_redirects=True)
    assert hero.image_courante() is not None
    page = app.test_client().get("/decouvrir").get_data(as_text=True)
    assert 'alt="Sans Pillow"' in page or "Sans Pillow" in page

def test_23_deplacer_l_image_ne_change_pas_le_site_public(app):
    """Le cadrage non publié reste un brouillon : les visiteurs ne bougent pas."""
    client = connecter(app, "Aupairworld Mada")
    televerser(client, png(900, 400))
    client.post("/admin/images/banniere/reglages", data={
        "csrf_token": jeton(client), "enabled": "1",
        "focus_x": "50", "focus_y": "50", "zoom": "100",
    }, follow_redirects=True)
    client.post("/admin/images/banniere/publier", data={"csrf_token": jeton(client)}, follow_redirects=True)
    assert "--hero-fx: 50%" in app.test_client().get("/decouvrir").get_data(as_text=True)

    # Le fondateur recadre… sans publier
    client.post("/admin/images/banniere/reglages", data={
        "csrf_token": jeton(client), "enabled": "1",
        "focus_x": "20", "focus_y": "80", "zoom": "180",
        "focus_x_mobile": "70", "focus_y_mobile": "15", "zoom_mobile": "240",
    }, follow_redirects=True)
    public = app.test_client().get("/decouvrir").get_data(as_text=True)
    assert "--hero-fx: 50%" in public, "le public garde le cadrage publié"
    assert "--hero-fmoz: 70%" not in public and "--hero-fx-m: 50%" in public
    assert hero.etat()["modifie"] is True, "le tableau de bord signale le brouillon"

    # … puis publie : là seulement, le cadrage change pour tout le monde
    client.post("/admin/images/banniere/publier", data={"csrf_token": jeton(client)}, follow_redirects=True)
    public = app.test_client().get("/decouvrir").get_data(as_text=True)
    assert "--hero-fx: 20%" in public and "--hero-fy: 80%" in public
    assert "--hero-fx-m: 70%" in public and "--hero-fy-m: 15%" in public


def test_24_televerser_ne_decoche_pas_l_activation(app):
    client = connecter(app, "Aupairworld Mada")
    televerser(client, png(700, 300, teinte=20))
    client.post("/admin/images/banniere/reglages", data={
        "csrf_token": jeton(client), "enabled": "1", "title": "Titre conservé",
    }, follow_redirects=True)
    televerser(client, png(700, 300, teinte=110))     # remplacement simple
    assert hero.reglages(brouillon=True)["enabled"] is True
    assert hero.reglages(brouillon=True)["title"] == "Titre conservé"

def test_25_une_photo_ne_devient_jamais_un_png_plus_lourd(app):
    """Défaut réel trouvé en recette : un JPEG de 150 Ko repartait en PNG de 1 Mo."""
    pytest.importorskip("PIL", reason="test de l'optimisation : Pillow requis")
    import io
    from PIL import Image

    tampon = io.BytesIO()
    Image.new("RGB", (1600, 700), (40, 90, 140)).save(tampon, "JPEG", quality=88)
    original = tampon.getvalue()

    octets, mime, largeur, hauteur = hero.optimiser(original)
    assert mime != "image/png", "une photo JPEG ne doit jamais être convertie en PNG"
    assert len(octets) <= len(original), "l'image servie ne doit pas peser plus lourd que l'envoyée"
    assert (largeur, hauteur) == (1600, 700)

    # Une capture PNG, elle, reste du PNG tant qu'elle est légère.
    petit_png = png(320, 160)
    octets_png, mime_png, _, _ = hero.optimiser(petit_png)
    assert mime_png in ("image/png", "image/webp")


def test_26_image_servie_plus_legere_qu_a_l_envoi(app):
    pytest.importorskip("PIL")
    import io
    from PIL import Image

    client = connecter(app, "Aupairworld Mada")
    tampon = io.BytesIO()
    Image.new("RGB", (2400, 1000), (200, 120, 40)).save(tampon, "JPEG", quality=92)
    envoyee = tampon.getvalue()
    televerser(client, envoyee, nom="photo.jpg")
    image = hero.image_brouillon()
    assert image.size < len(envoyee), "stockage allégé"
    assert image.width <= hero.LARGEUR_MAX
    assert image.mime == "image/webp"
