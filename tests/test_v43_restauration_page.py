# -*- coding: utf-8 -*-
"""Build 1.019.0 — restaurer sa base depuis l'interface, sans ligne de commande.

Pourquoi cette page existe : le plan gratuit de Render n'offre **ni shell ni
SSH**, et sa base PostgreSQL expire. Sans elle, la sauvegarde complète serait un
fichier qu'on ne pourrait plus jamais réinjecter sur l'hébergeur.

Ces tests vérifient les garde-fous **et** le fonctionnement réel :
accès réservé au fondateur, mot de passe, phrase de confirmation, contrôle du
fichier avant écriture, copie de secours, retour arrière, audit, fermeture des
sessions.
"""
from __future__ import annotations

import gzip
import io
import json
import tempfile

import pytest

from app import create_app
from app.backup import controler, exporter
from app.extensions import db
from app.models import AuditLog, Module, Subject, User

PHRASE = "REMPLACER LA BASE"


@pytest.fixture()
def app():
    application = create_app("testing")
    application.config.update(
        SECRET_KEY="test-secret-key",
        PREFERRED_SCHEME="http",
        SERVER_NAME=None,
        WTF_CSRF_ENABLED=False,
        UPLOAD_FOLDER=tempfile.mkdtemp(),
        TZ_OFFSET=3,
        TESTING=True,
    )
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


def _compte(username="patron", role="super_admin"):
    u = User(username=username, role=role, status="active", must_change_password=False)
    u.set_password("MotDePasse2026!")
    db.session.add(u)
    db.session.commit()
    return u


def _connexion(app, username="patron"):
    client = app.test_client()
    import re
    page = client.get("/auth/connexion").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": username,
                                         "password": "MotDePasse2026!"})
    return client


def _fichier_valide() -> bytes:
    """Une vraie sauvegarde produite par l'application."""
    octets, _ = exporter()
    return octets


def _envoi(client, contenu: bytes | None, mot_de_passe="MotDePasse2026!", phrase=PHRASE,
           nom="sauvegarde.json.gz"):
    """Envoie le formulaire comme un navigateur : jeton CSRF inclus."""
    import re
    page = client.get("/admin/sauvegardes/restaurer").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    donnees = {"password": mot_de_passe, "confirmation": phrase, "csrf_token": jeton}
    if contenu is not None:
        donnees["sauvegarde"] = (io.BytesIO(contenu), nom)
    return client.post("/admin/sauvegardes/restaurer", data=donnees,
                       content_type="multipart/form-data")


# ---------------------------------------------------------------------------
# 1. Accès : personne d'autre que le fondateur
# ---------------------------------------------------------------------------
def test_anonyme_est_redirige(app):
    reponse = app.test_client().get("/admin/sauvegardes/restaurer")
    assert reponse.status_code == 302
    assert "/auth/connexion" in reponse.headers["Location"]


def test_professeur_recoit_403(app):
    _compte("prof", role="admin")
    client = _connexion(app, "prof")
    assert client.get("/admin/sauvegardes/restaurer").status_code == 403


def test_eleve_recoit_403(app):
    _compte("eleve", role="user")
    client = _connexion(app, "eleve")
    assert client.get("/admin/sauvegardes/restaurer").status_code == 403


def test_fondateur_voit_le_formulaire(app):
    _compte()
    client = _connexion(app)
    reponse = client.get("/admin/sauvegardes/restaurer")
    assert reponse.status_code == 200
    page = reponse.get_data(as_text=True)
    assert PHRASE in page
    assert 'name="sauvegarde"' in page
    assert 'type="password"' in page


# ---------------------------------------------------------------------------
# 2. Garde-fous : rien n'est écrit tant que tout n'est pas conforme
# ---------------------------------------------------------------------------
def test_mot_de_passe_incorrect_refuse(app):
    _compte()
    client = _connexion(app)
    avant = User.query.count()
    reponse = _envoi(client, _fichier_valide(), mot_de_passe="MauvaisMotDePasse1!")
    assert "Mot de passe incorrect" in reponse.get_data(as_text=True)
    assert User.query.count() == avant


def test_phrase_de_confirmation_inexacte_refusee(app):
    _compte()
    client = _connexion(app)
    reponse = _envoi(client, _fichier_valide(), phrase="remplacer la base svp")
    assert "Recopiez exactement" in reponse.get_data(as_text=True)


def test_fichier_absent_refuse(app):
    _compte()
    client = _connexion(app)
    reponse = _envoi(client, None)
    assert "Choisissez le fichier" in reponse.get_data(as_text=True)


def test_fichier_non_gzip_refuse(app):
    _compte()
    client = _connexion(app)
    reponse = _envoi(client, b"ceci n est pas une archive")
    assert "gzip" in reponse.get_data(as_text=True)


def test_json_sans_enveloppe_refuse(app):
    _compte()
    client = _connexion(app)
    reponse = _envoi(client, gzip.compress(json.dumps({"bonjour": 1}).encode()))
    assert "pas une sauvegarde TIC MASTER" in reponse.get_data(as_text=True)


def test_table_inconnue_refusee(app):
    _compte()
    octets, _ = exporter()
    enveloppe = json.loads(gzip.decompress(octets))
    enveloppe["tables"]["table_qui_n_existe_pas"] = [{"id": 1}]
    reponse = _envoi(_connexion(app), gzip.compress(json.dumps(enveloppe).encode()))
    assert "tables inconnues" in reponse.get_data(as_text=True)


def test_sauvegarde_sans_compte_refusee(app):
    """Se restaurer sans compte reviendrait à s'enfermer dehors."""
    _compte()
    octets, _ = exporter()
    enveloppe = json.loads(gzip.decompress(octets))
    enveloppe["tables"]["users"] = []
    reponse = _envoi(_connexion(app), gzip.compress(json.dumps(enveloppe).encode()))
    assert "sans aucun compte" in reponse.get_data(as_text=True)


def test_controle_accepte_une_vraie_sauvegarde(app):
    _compte()                      # une sauvegarde sans compte est refusée (garde-fou)
    rapport = controler(_fichier_valide())
    assert rapport["total"] > 0
    assert rapport["tables"] == len(rapport["detail"])
    assert rapport["format"] == 1


# ---------------------------------------------------------------------------
# 3. Restauration réelle
# ---------------------------------------------------------------------------
def test_restauration_reelle_remet_les_donnees(app):
    patron = _compte()
    sujet = Subject.query.first()
    module = Module(title="Cours témoin", slug="cours-temoin", subject_id=sujet.id,
                    status="published", created_by=patron.id)
    db.session.add(module)
    db.session.commit()
    identifiant = module.id

    client = _connexion(app)
    sauvegarde = _fichier_valide()          # contient le cours témoin

    # On détruit ensuite la donnée : la restauration doit la faire revenir.
    from app.models import Lesson
    db.session.query(Lesson).delete()
    db.session.delete(module)
    db.session.commit()
    assert not Module.query.filter_by(slug="cours-temoin").first()

    reponse = _envoi(client, sauvegarde)
    assert reponse.status_code == 200
    page = reponse.get_data(as_text=True)
    assert "Restauration terminée" in page
    assert Module.query.filter_by(slug="cours-temoin").first() is not None
    assert Module.query.filter_by(slug="cours-temoin").first().id == identifiant


def test_restauration_inscrit_l_action_au_journal(app):
    _compte()
    client = _connexion(app)
    _envoi(client, _fichier_valide())
    entrees = AuditLog.query.filter_by(action="backup.restored").all()
    assert entrees, "l'opération doit être auditable"
    assert "sauvegarde.json.gz" in entrees[0].target


def test_restauration_ferme_les_sessions(app):
    _compte()
    client = _connexion(app)
    reponse = _envoi(client, _fichier_valide())
    # Le cookie d'authentification est effacé par la réponse.
    cookies = reponse.headers.getlist("Set-Cookie")
    assert any("tic_auth" in c for c in cookies), "la session doit être fermée"
    from app.models import AuthSession
    assert AuthSession.query.count() == 0


def test_copie_de_secours_creee(app):
    _compte()
    client = _connexion(app)
    _envoi(client, _fichier_valide())
    from pathlib import Path
    dossier = Path(app.instance_path) / "sauvegardes"
    copies = list(dossier.glob("avant-restauration-*.json.gz"))
    assert copies, "l'état précédent doit être sauvegardé avant remplacement"
    # et cette copie est elle-même une sauvegarde valide
    assert controler(copies[0].read_bytes())["total"] >= 0


def test_le_fichier_televerse_n_est_pas_conserve(app):
    """Le fichier reçu sert une fois puis disparaît : pas d'espace gaspillé."""
    _compte()
    client = _connexion(app)
    from pathlib import Path
    dossier = Path(app.instance_path) / "sauvegardes"

    def recenses():
        if not dossier.exists():
            return set(), set()
        return ({f.name for f in dossier.glob("restauration-*.json.gz")},
                {f.name for f in dossier.glob("avant-restauration-*.json.gz")})

    avant_recus, avant_copies = recenses()
    _envoi(client, _fichier_valide())
    apres_recus, apres_copies = recenses()

    # Aucun nouveau fichier téléversé ne subsiste, et une copie de sécurité
    # de plus existe (comparaison par nom : insensible aux fichiers déjà là).
    assert apres_recus <= avant_recus, "le fichier téléversé doit être supprimé après usage"
    assert len(apres_copies - avant_copies) == 1, "la copie de secours doit rester"


def test_telechargement_d_une_copie_locale(app):
    _compte()
    client = _connexion(app)
    page = _envoi(client, _fichier_valide())
    assert page.status_code == 200
    from pathlib import Path
    nom = sorted(Path(app.instance_path, "sauvegardes").glob("avant-restauration-*.json.gz"))[0].name
    client2 = _connexion(app)
    reponse = client2.get(f"/admin/sauvegardes/restaurer/{nom}")
    assert reponse.status_code == 200
    assert reponse.data[:2] == b"\x1f\x8b"


def test_telechargement_refuse_un_nom_arbitraire(app):
    _compte()
    client = _connexion(app)
    assert client.get("/admin/sauvegardes/restaurer/autre-chose.json.gz").status_code == 404
    assert client.get("/admin/sauvegardes/restaurer/..%2F..%2Fconfig.py").status_code == 404
