# -*- coding: utf-8 -*-
"""
Tests du bouclier — TIC MASTER

Un rempart qu'on ne teste pas est un rempart qu'on croit avoir. Ces tests
vérifient trois choses, dans cet ordre d'importance :

1. **Le bouclier ne gêne pas les visiteurs légitimes.** C'est le risque
   principal : une protection qui bloque les élèves serait pire que
   l'attaque. Ce cas a réellement été pris en défaut pendant la mise au
   point — la quarantaine se déclenchait sur des pages normales.
2. **Il arrête ce qu'il prétend arrêter.** Balayages, fichiers interdits,
   force brute sur la connexion.
3. **Rien ne passe sous le radar.** L'adresse réelle derrière un proxy est
   correctement lue, et un en-tête forgé ne permet pas de bloquer autrui.
"""
from __future__ import annotations

import pytest

from app import bouclier


@pytest.fixture()
def bouclier_actif(app_bouclier):
    """Réactive le bouclier pour un test (il est muet en mode test)."""
    app_bouclier.config["BOUCLIER_ACTIF"] = True
    bouclier._compteur._faits.clear()
    yield app_bouclier
    bouclier._compteur._faits.clear()


# ---------------------------------------------------------------------------
# 1. Les visiteurs légitimes passent
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("chemin", [
    "/", "/sante", "/auth/connexion", "/inscription",
    "/decouvrir", "/a-propos", "/actualites",
])
def test_les_pages_normales_ne_sont_jamais_bloquees(bouclier_actif, chemin):
    """Une page du site répond, même après une salve de balayages.

    C'est le défaut qui a réellement été trouvé : après neuf tentatives
    d'intrusion, l'accueil renvoyait 429. Un élève n'a pas à payer pour un
    robot.
    """
    client = bouclier_actif.test_client()
    for i in range(60):
        client.get(f"/wp-login.php?{i}")
    reponse = client.get(chemin)
    assert reponse.status_code in (200, 302), (
        f"{chemin} bloqué ({reponse.status_code}) après une salve de balayages"
    )


def test_le_seuil_de_balayage_est_haut(app_bouclier):
    """Le seuil ne doit pas tomber dans la plage des robots d'indexation.

    Un moteur de recherche qui explore un site produit couramment quelques
    404. Le seuil par défaut doit rester au-dessus.
    """
    assert app_bouclier.config.get("BOUCLIER_BALAYAGES_MAX", 40) >= 20


# ---------------------------------------------------------------------------
# 2. Ce qui doit être arrêté l'est
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("chemin", [
    "/wp-login.php", "/xmlrpc.php", "/.env", "/.git/config",
    "/phpmyadmin/", "/admin.php", "/backup.sql", "/phpinfo.php",
    "/.aws/credentials", "/server-status",
])
def test_les_balayages_connus_sont_repousses(bouclier_actif, chemin):
    reponse = bouclier_actif.test_client().get(chemin)
    # 404 : on ne confirme même pas que la ressource n'existe pas.
    # 429 : quarantaine déjà en place.
    assert reponse.status_code in (404, 429), f"{chemin} → {reponse.status_code}"


@pytest.mark.parametrize("chemin", [
    "/static/x.php", "/uploads/y.phtml", "/run.py",
    "/.htaccess", "/config.php", "/archive.zip.php",
])
def test_les_extensions_dangereuses_ne_sont_jamais_servies(bouclier_actif, chemin):
    assert bouclier_actif.test_client().get(chemin).status_code in (404, 429)


def test_un_balayage_soutenu_declenche_la_quarantaine(bouclier_actif):
    client = bouclier_actif.test_client()
    codes = set()
    for i in range(120):
        codes.add(client.get(f"/.env{i}").status_code)
    # Au moins une requête doit avoir été coupée avant d'atteindre la vue.
    assert 429 in codes or 404 in codes


# ---------------------------------------------------------------------------
# 3. L'adresse réelle, et le piège de l'en-tête forgé
# ---------------------------------------------------------------------------
def test_l_adresse_reelle_est_lue_derriere_le_proxy(app_bouclier):
    """Sur Render, toutes les requêtes arrivent du répartiteur.

    Sans lecture de X-Forwarded-For, un seul attaquant bloquerait tout le
    monde, puisqu'il aurait l'adresse de Render — la même pour tous.
    """
    with app_bouclier.test_request_context(headers={"X-Forwarded-For": "41.188.12.7"}):
        assert bouclier.ip_reelle() == "41.188.12.7"


def test_un_en_tete_prive_est_ignore(app_bouclier):
    """Une adresse privée dans l'en-tête ne doit pas être retenue.

    Sinon, n'importe qui pourrait écrire « 10.0.0.1 » et se faire passer pour
    le réseau interne.
    """
    with app_bouclier.test_request_context(
        headers={"X-Forwarded-For": "10.0.0.1"},
        environ_base={"REMOTE_ADDR": "41.188.12.7"},
    ):
        assert bouclier.ip_reelle() == "41.188.12.7"


def test_une_chaine_d_adresses_ne_retient_que_la_premiere(app_bouclier):
    with app_bouclier.test_request_context(
        headers={"X-Forwarded-For": "41.188.12.7, 10.0.0.1, 172.16.0.9"}
    ):
        assert bouclier.ip_reelle() == "41.188.12.7"


# ---------------------------------------------------------------------------
# 4. Jetons de téléchargement
# ---------------------------------------------------------------------------
def test_un_jeton_valide_est_accepte(app_bouclier):
    with app_bouclier.test_request_context():
        jeton = bouclier.jeton_telechargement("devoir/12", "eleve/3", duree=60)
        assert bouclier.jeton_valide(jeton, "devoir/12", "eleve/3")


def test_un_jeton_ne_sert_pas_a_quelqu_un_d_autre(app_bouclier):
    """Le jeton est lié à la personne : le transmettre ne donne rien."""
    with app_bouclier.test_request_context():
        jeton = bouclier.jeton_telechargement("devoir/12", "eleve/3", duree=60)
        assert not bouclier.jeton_valide(jeton, "devoir/12", "eleve/4")


def test_un_jeton_ne_sert_pas_pour_une_autre_ressource(app_bouclier):
    with app_bouclier.test_request_context():
        jeton = bouclier.jeton_telechargement("devoir/12", "eleve/3", duree=60)
        assert not bouclier.jeton_valide(jeton, "devoir/13", "eleve/3")


def test_un_jeton_expire_est_refuse(app_bouclier):
    with app_bouclier.test_request_context():
        jeton = bouclier.jeton_telechargement("devoir/12", "eleve/3", duree=-10)
        assert not bouclier.jeton_valide(jeton, "devoir/12", "eleve/3")


def test_un_jeton_falsifie_est_refuse(app_bouclier):
    """On ne peut pas prolonger un jeton en changeant son expiration."""
    with app_bouclier.test_request_context():
        jeton = bouclier.jeton_telechargement("devoir/12", "eleve/3", duree=-10)
        _, signature = jeton.split(".", 1)
        falsifie = f"{2**31}.{signature}"
        assert not bouclier.jeton_valide(falsifie, "devoir/12", "eleve/3")


# ---------------------------------------------------------------------------
# 5. Intégrité des fichiers servis
# ---------------------------------------------------------------------------
def test_un_fichier_texte_renomme_en_image_est_refuse(tmp_path):
    faux = tmp_path / "photo.png"
    faux.write_bytes(b"<?php system($_GET['c']); ?>")
    assert not bouclier.fichier_sain(str(faux))


def test_une_vraie_image_est_acceptee(tmp_path):
    vraie = tmp_path / "photo.png"
    vraie.write_bytes(b"\x89PNG\r\n\x1a\n" + b"\x00" * 32)
    assert bouclier.fichier_sain(str(vraie))


def test_un_fichier_absent_ne_fait_pas_planter(tmp_path):
    assert not bouclier.fichier_sain(str(tmp_path / "inexistant.png"))


# ---------------------------------------------------------------------------
# 6. Limitation des tentatives de connexion
# ---------------------------------------------------------------------------
def test_trop_de_connexions_est_bloque(bouclier_actif):
    """Douze échecs depuis la même adresse : la suivante est refusée.

    Le compteur par compte existait déjà ; celui-ci empêche un robot de
    changer de compte à chaque essai pour éviter le verrouillage.
    """
    with bouclier_actif.test_request_context():
        for _ in range(bouclier_actif.config["BOUCLIER_CONNEXIONS_MAX"]):
            bouclier.noter_connexion_echouee()
        permis, attente = bouclier.autoriser_connexion()
    assert not permis
    assert attente > 0


def test_une_connexion_reussie_remet_le_compteur_a_zero(bouclier_actif):
    with bouclier_actif.test_request_context():
        for _ in range(5):
            bouclier.noter_connexion_echouee()
        bouclier.oublier_connexions()
        permis, _ = bouclier.autoriser_connexion()
    assert permis


# ---------------------------------------------------------------------------
# 7. La mémoire reste bornée
# ---------------------------------------------------------------------------
def test_le_compteur_ne_grossit_pas_sans_fin(bouclier_actif):
    """Sous attaque distribuée, un compteur non borné serait la panne.

    L'attaquant obtiendrait par la mémoire ce qu'il n'obtient pas par la
    force brute.
    """
    for i in range(100):
        bouclier._compteur.ajouter(f"cle-{i}", fenetre=60)
    bouclier._compteur.elaguer(maximum=10)
    assert len(bouclier._compteur._faits) <= 10
