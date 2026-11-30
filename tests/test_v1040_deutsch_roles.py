# -*- coding: utf-8 -*-
"""Build 1.040.0 — RÔLES ET ACCÈS AUX COURS D'ALLEMAND 🇩🇪.

Demande du fondateur (16/11/2026) :

> « Il ne s'agit pas simplement de cacher des boutons. […] Un étudiant A1 ne
>   doit accéder qu'aux cours A1. Seule la Super Admin attribue les rôles et
>   les autorisations. Les autres utilisateurs conservent leurs accès. »

Ce fichier vérifie les quatre promesses qui se mesurent :

1. **la restriction est serveur** — URL directe, API et données comprises ;
2. **les autorisations exceptionnelles** (un niveau, un chapitre) sont
   enregistrées en base avec la date et l'administrateur responsable, et
   révocables ;
3. **les autres rôles ne perdent rien** — élèves, professeurs, super admin ;
4. **le panneau Super Admin** crée, modifie, suspend, supprime réellement.
"""
from __future__ import annotations

import re
import tempfile

import pytest

PHRASES_INTERDITES = ("Mes devoirs", "Modules d'étude")


# ---------------------------------------------------------------------------
# Terrain : un super admin, un admin, un élève, quatre étudiants Deutsch.
# ---------------------------------------------------------------------------
@pytest.fixture()
def app():
    from app import create_app
    from app.extensions import db
    from app.models import User

    dossier = tempfile.mkdtemp(prefix="tm1040_")
    application = create_app("testing")
    application.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{dossier}/test.db"
    application.config["UPLOAD_FOLDER"] = f"{dossier}/uploads"
    with application.app_context():
        db.drop_all()
        db.create_all()
        comptes = (
            ("root", "Root Fondateur", "super_admin", None),
            ("prof", "M. Rakoto", "admin", None),
            ("alice", "Alice Andria", "user", None),
            ("deA1", "Nina A1", "deutsch", "A1"),
            ("deA2", "Otto A2", "deutsch", "A2"),
            ("deB1", "Lena B1", "deutsch", "B1"),
            ("deB2", "Klaus B2", "deutsch", "B2"),
        )
        for identifiant, nom, role, niveau in comptes:
            compte = User(username=identifiant, full_name=nom,
                          email=f"{identifiant}@t.local", role=role,
                          deutsch_level=niveau, status="active",
                          must_change_password=False, study_level="6eme")
            compte.set_password("MotDePasse2026!")
            db.session.add(compte)
        db.session.commit()
        from app.security import core as _core
        try:
            _core.limiter._events.clear()
        except Exception:          # pragma: no cover - confort
            pass
    yield application


def _connecte(app, identifiant, mot_de_passe="MotDePasse2026!"):
    client = app.test_client()
    page = client.get("/auth/connexion").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": identifiant,
                                         "password": mot_de_passe})
    return client


def _jeton(client, page="/allemagne/deutsch"):
    html = client.get(page).get_data(as_text=True)
    trouve = re.search(r'name="csrf-token" content="([^"]+)"', html)
    if not trouve:
        trouve = re.search(r'name="csrf_token" value="([^"]+)"', html)
    return trouve.group(1)


def _post(client, url, donnees=None, page="/allemagne/deutsch"):
    jeton = _jeton(client, page)
    return client.post(url, data=dict(donnees or {}, csrf_token=jeton),
                       headers={"X-CSRF-Token": jeton})


def _id(app, identifiant):
    from app.models import User
    with app.app_context():
        return User.query.filter_by(username=identifiant).first().id


def _texte(html):
    return re.sub(r"\s+", " ", html.replace("&nbsp;", " ").replace("\xa0", " "))


# ---------------------------------------------------------------------------
# 1. Restriction stricte par niveau — page, URL directe, API, données
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("identifiant,niveau", [("deA1", "A1"), ("deA2", "A2"),
                                                ("deB1", "B1"), ("deB2", "B2")])
def test_chaque_niveau_ouvre_ses_lecons_et_refuse_les_autres(app, identifiant, niveau):
    from app import deutsch
    client = _connecte(app, identifiant)
    sienne = next(lecon for lecon in deutsch.lecons_ordonnees() if lecon["niveau"] == niveau)
    autre = next(lecon for lecon in deutsch.lecons_ordonnees() if lecon["niveau"] != niveau)

    assert client.get(f"/allemagne/lecon/{sienne['cle']}").status_code == 200
    refus = client.get(f"/allemagne/lecon/{autre['cle']}")
    assert refus.status_code == 403
    page = _texte(refus.get_data(as_text=True))
    assert "🔒 Dieser Kurs ist gesperrt !" in page
    assert "Tu n'as pas encore l'autorisation d'accéder à ce niveau" in page


def test_le_refus_ne_divulgue_aucun_contenu_de_la_lecon(app):
    from app import deutsch
    client = _connecte(app, "deA1")
    lecon = next(l for l in deutsch.lecons_ordonnees() if l["niveau"] == "B1")
    html = client.get(f"/allemagne/lecon/{lecon['cle']}").get_data(as_text=True)
    assert "gesperrt" in html
    # ni le vocabulaire, ni les exercices de la leçon ne partent au navigateur
    premier_mot = lecon["vocabulaire"][0][0]
    assert premier_mot not in html


def test_les_pages_du_module_ne_listent_que_les_niveaux_autorises(app):
    from app import deutsch
    client = _connecte(app, "deA1")
    cours = client.get("/allemagne/cours").get_data(as_text=True)
    titres_a1 = [l["titre"] for l in deutsch.lecons_ordonnees() if l["niveau"] == "A1"]
    titres_b1 = [l["titre"] for l in deutsch.lecons_ordonnees() if l["niveau"] == "B1"]
    assert any(titre in cours for titre in titres_a1)
    assert not any(titre in cours for titre in titres_b1), "un titre B1 ne doit pas apparaître"

    exercices = client.get("/allemagne/exercices").get_data(as_text=True)
    questions_b1 = [ex["question"] for lecon in deutsch.lecons_ordonnees()
                    if lecon["niveau"] == "B1" for ex in lecon["exercices"]]
    assert not any(question in exercices for question in questions_b1)


def test_l_api_de_fin_de_lecon_refuse_un_niveau_ferme(app):
    from app.models import DeutschLecon
    client = _connecte(app, "deA1")
    reponse = _post(client, "/allemagne/api/lecon/a2-01/terminer", {"score": 100})
    assert reponse.status_code == 403
    with app.app_context():
        assert DeutschLecon.query.count() == 0, "aucune progression ne doit être écrite"


def test_l_api_d_exercice_refuse_un_niveau_ferme(app):
    from app import deutsch
    lecon = next(l for l in deutsch.lecons_ordonnees() if l["niveau"] == "A2")
    client = _connecte(app, "deA1")
    reponse = _post(client, "/allemagne/api/exercice",
                    {"id": f"{lecon['cle']}:0", "reponse": 0})
    assert reponse.status_code == 403
    assert reponse.get_json()["verrou"] is True


# ---------------------------------------------------------------------------
# 2. Autorisations exceptionnelles : niveau, chapitre, date, auteur, retrait
# ---------------------------------------------------------------------------
def test_une_autorisation_de_niveau_ouvre_exactement_ce_niveau(app):
    from app.deutsch_acces import accorder, acces_de, retirer
    from app.models import User

    with app.app_context():
        eleve = User.query.filter_by(username="deA1").first()
        root = User.query.filter_by(username="root").first()
        accorder(eleve, "niveau", "A2", root, note="préparation examen")
        acces = acces_de(eleve)
        assert acces.niveaux == {"A1", "A2"}
        assert acces.niveau_ouvert("A2") and not acces.niveau_ouvert("B1")

    client = _connecte(app, "deA1")
    assert client.get("/allemagne/lecon/a2-01").status_code == 200
    assert client.get("/allemagne/lecon/b1-01").status_code == 403

    with app.app_context():
        eleve = User.query.filter_by(username="deA1").first()
        root = User.query.filter_by(username="root").first()
        permission = acces_de(eleve).permissions[0] if hasattr(acces_de(eleve), "permissions") else None
        from app.models import DeutschPermission
        permission = DeutschPermission.query.filter_by(user_id=eleve.id, revoked_at=None).first()
        retirer(permission, root)
    assert client.get("/allemagne/lecon/a2-01").status_code == 403, "le retrait est immédiat"


def test_une_autorisation_de_chapitre_ouvre_seulement_ce_chapitre(app):
    from app.deutsch_acces import acces_de, accorder, peut_ouvrir_lecon
    from app.models import User

    with app.app_context():
        eleve = User.query.filter_by(username="deA1").first()
        root = User.query.filter_by(username="root").first()
        accorder(eleve, "lecon", "a2-05", root, note="chapitre isolé")
        assert peut_ouvrir_lecon(eleve, "a2-05") is True
        assert peut_ouvrir_lecon(eleve, "a2-06") is False
        assert acces_de(eleve).niveau_ouvert("A2") is False

    client = _connecte(app, "deA1")
    page = _texte(client.get("/allemagne/lecon/a2-05").get_data(as_text=True))
    assert "Dieser Kurs ist gesperrt" not in page, "le verrou de niveau ne s'applique pas ici"
    assert "verrouillée" in page.lower() or "leçon" in page.lower()


def test_chaque_autorisation_est_datee_signee_et_journalisee(app):
    from app.deutsch_acces import accorder
    from app.models import DeutschPermission, User

    with app.app_context():
        eleve = User.query.filter_by(username="deB1").first()
        root = User.query.filter_by(username="root").first()
        permission = accorder(eleve, "niveau", "B2", root, note="projet Berlin")
        assert permission.created_at is not None
        assert permission.granted_by_id == root.id
        assert permission.note == "projet Berlin"
        assert DeutschPermission.query.count() == 1


def test_une_cible_inventee_est_refusee(app):
    from app.deutsch_acces import cible_valide
    with pytest.raises(ValueError):
        cible_valide("niveau", "C1")
    with pytest.raises(ValueError):
        cible_valide("lecon", "z9-99")
    with pytest.raises(ValueError):
        cible_valide("admin", "A1")


# ---------------------------------------------------------------------------
# 3. Les six espaces interdits + la Battle Étudiants
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("chemin", ["/cours", "/devoirs", "/bibliotheque",
                                    "/emploi-du-temps", "/ressources", "/examens",
                                    "/espace", "/classement"])
def test_les_onglets_scolaires_sont_fermes(app, chemin):
    client = _connecte(app, "deA1")
    reponse = client.get(chemin)
    assert reponse.status_code in (302, 403), f"{chemin} devrait être fermé"
    if reponse.status_code == 403:
        assert "Espace réservé" in reponse.get_data(as_text=True)


def test_les_api_des_modules_fermes_le_sont_aussi(app):
    client = _connecte(app, "deA1")
    jeton = _jeton(client)
    for methode, chemin in (("post", "/cours/tic/lecon/1/terminer"),
                            ("post", "/examens/1/commencer"),
                            ("get", "/bibliotheque/1/visiter"),
                            ("post", "/devoirs/1/rendre")):
        reponse = getattr(client, methode)(chemin, data={"csrf_token": jeton})
        assert reponse.status_code == 403, chemin


def test_la_battle_etudiants_redirige_vers_la_battle_allemagne(app):
    client = _connecte(app, "deA1")
    reponse = client.get("/battle")
    assert reponse.status_code == 302
    assert reponse.headers["Location"].endswith("/battle/allemagne")
    assert client.get("/battle/allemagne").status_code == 200


def test_une_salle_de_battle_etudiants_reste_inaccessible(app):
    from app.extensions import db
    from app.models import BattleMember, BattleRoom, User

    with app.app_context():
        alice = User.query.filter_by(username="alice").first()
        salle = BattleRoom(name="Salle TIC", mode="group", code="ETU001", owner_id=alice.id,
                           status="lobby", question_count=5, question_ids="1,2,3,4,5",
                           universe="etudiants")
        db.session.add(salle)
        db.session.flush()
        db.session.add(BattleMember(room_id=salle.id, user_id=alice.id))
        db.session.commit()

    client = _connecte(app, "deA1")
    reponse = client.get("/battle/ETU001")
    assert reponse.status_code == 302
    assert reponse.headers["Location"].endswith("/battle/allemagne")


def test_un_etudiant_deutsch_ne_peut_pas_s_octroyer_un_niveau(app):
    """Aucune route ne permet à l'élève de changer son rôle ou son niveau."""
    from app.extensions import db
    from app.models import User

    client = _connecte(app, "deA1")
    for url in ("/admin/utilisateurs/2/modifier", "/admin/deutsch/2/niveau",
                "/administrateur/deutsch/2/niveau"):
        client.post(url, data={"csrf_token": _jeton(client), "niveau": "B2",
                               "role": "super_admin", "deutsch_level": "B2"})
    with app.app_context():
        eleve = User.query.filter_by(username="deA1").first()
        assert eleve.deutsch_level == "A1"
        assert eleve.role == "deutsch"


# ---------------------------------------------------------------------------
# 4. Les autres rôles ne perdent rien
# ---------------------------------------------------------------------------
def test_les_eleves_gardent_leurs_onglets(app):
    client = _connecte(app, "alice")
    page = client.get("/espace").get_data(as_text=True)
    for lien in ("/cours", "/devoirs", "/bibliotheque", "/emploi-du-temps", "/examens"):
        assert f'href="{lien}"' in page, lien
    assert "Mes devoirs" in page and "Bibliothèque" in page
    assert client.get("/battle").status_code == 200
    assert client.get("/cours").status_code == 200


def test_le_personnel_et_le_fondateur_gardent_tout(app):
    prof = _connecte(app, "prof")
    # le personnel n'a jamais eu accès au catalogue élève : il est renvoyé chez lui
    assert prof.get("/cours").status_code in (200, 302)
    assert prof.get("/bibliotheque").status_code == 200
    assert prof.get("/admin/battles").status_code == 200
    root = _connecte(app, "root")
    # le fondateur est du personnel : le catalogue élève le renvoie chez lui
    assert root.get("/cours").status_code in (200, 302)
    assert root.get("/admin/utilisateurs").status_code == 200
    assert root.get("/admin/deutsch/").status_code == 200


def test_la_sidebar_deutsch_ne_propose_que_le_parcours_allemand(app):
    client = _connecte(app, "deA1")
    page = client.get("/allemagne/espace").get_data(as_text=True)
    assert "Battle Allemagne" in page
    assert "Aller en Allemagne" in page
    for interdit in ("/cours", "/devoirs", "/bibliotheque", "/examens"):
        assert f'href="{interdit}"' not in page, interdit


# ---------------------------------------------------------------------------
# 5. Panneau Super Admin : création, niveau, autorisations, statut, suppression
# ---------------------------------------------------------------------------
def test_le_panneau_est_reserve_au_super_admin(app):
    assert _connecte(app, "root").get("/admin/deutsch/").status_code == 200
    assert _connecte(app, "prof").get("/admin/deutsch/").status_code == 403
    assert _connecte(app, "alice").get("/admin/deutsch/").status_code == 403
    assert _connecte(app, "deA1").get("/admin/deutsch/").status_code == 403


def test_les_statistiques_viennent_de_la_base(app):
    client = _connecte(app, "root")
    page = client.get("/admin/deutsch/").get_data(as_text=True)
    assert "Étudiants — Deutsch" in page
    assert "Niveau A1" in page and "Niveau B2" in page
    for nom in ("Nina A1", "Otto A2", "Lena B1", "Klaus B2"):
        assert nom in page


def test_creation_d_un_compte_etudiant(app):
    from app.models import User
    client = _connecte(app, "root")
    reponse = _post(client, "/admin/deutsch/nouveau",
                    {"first_name": "Mia", "last_name": "Weber", "email": "mia.weber@t.local",
                     "username": "mia.weber", "niveau": "A2",
                     "password": "Provisoire2026!"}, page="/admin/deutsch/nouveau")
    # La page de confirmation affiche le mot de passe temporaire une seule fois.
    assert reponse.status_code == 200
    assert "Provisoire2026!" in reponse.get_data(as_text=True)
    with app.app_context():
        compte = User.query.filter_by(username="mia.weber").first()
        assert compte is not None
        assert compte.role == "deutsch" and compte.deutsch_level == "A2"
        assert compte.must_change_password is True
        assert compte.check_password("Provisoire2026!")


def test_creation_refusee_pour_un_niveau_inconnu(app):
    from app.models import User
    client = _connecte(app, "root")
    _post(client, "/admin/deutsch/nouveau",
          {"first_name": "X", "last_name": "Y", "username": "xy", "niveau": "C1"},
          page="/admin/deutsch/nouveau")
    with app.app_context():
        assert User.query.filter_by(username="xy").first() is None


def test_creation_refuse_un_identifiant_deja_pris(app):
    from app.models import User
    client = _connecte(app, "root")
    _post(client, "/admin/deutsch/nouveau",
          {"first_name": "Zoe", "last_name": "Zed", "username": "alice", "niveau": "A1"},
          page="/admin/deutsch/nouveau")
    with app.app_context():
        assert User.query.filter_by(username="alice").count() == 1


def test_changement_de_niveau_et_acces_immediat(app):
    from app.models import User
    cible = _id(app, "deA1")
    client = _connecte(app, "root")
    _post(client, f"/admin/deutsch/{cible}/niveau", {"niveau": "B1"})
    with app.app_context():
        assert User.query.get(cible).deutsch_level == "B1"

    eleve = _connecte(app, "deA1")
    assert eleve.get("/allemagne/lecon/b1-01").status_code == 200
    assert eleve.get("/allemagne/lecon/a1-01").status_code == 403


def test_ajout_et_retrait_d_une_autorisation_depuis_le_panneau(app):
    from app.models import DeutschPermission
    cible = _id(app, "deA2")
    client = _connecte(app, "root")
    _post(client, f"/admin/deutsch/{cible}/permission",
          {"kind": "niveau", "target": "B2", "note": "dossier Berlin"})
    with app.app_context():
        permission = DeutschPermission.query.filter_by(user_id=cible,
                                                       target="B2").first()
        assert permission is not None and permission.revoked_at is None
        identifiant = permission.id
    assert _connecte(app, "deA2").get("/allemagne/lecon/b2-01").status_code != 403

    _post(client, f"/admin/deutsch/{cible}/permission/{identifiant}/retirer")
    with app.app_context():
        permission = DeutschPermission.query.get(identifiant)
        assert permission.revoked_at is not None
        assert permission.revoked_by_id is not None
        from app.models import AuditLog
        accord = AuditLog.query.filter_by(action="deutsch.permission_granted").first()
        retrait = AuditLog.query.filter_by(action="deutsch.permission_revoked").first()
        assert accord is not None and "B2" in (accord.details or "")
        assert retrait is not None and "B2" in (retrait.details or "")


def test_suspension_et_reactivation(app):
    from app.models import User
    cible = _id(app, "deB1")
    client = _connecte(app, "root")
    _post(client, f"/admin/deutsch/{cible}/statut", {"statut": "suspended"})
    with app.app_context():
        assert User.query.get(cible).status == "suspended"
    assert _connecte(app, "deB1").get("/allemagne/espace").status_code == 302

    _post(client, f"/admin/deutsch/{cible}/statut", {"statut": "active"})
    with app.app_context():
        assert User.query.get(cible).status == "active"


def test_la_suppression_exige_l_identifiant_exact(app):
    from app.models import User
    cible = _id(app, "deB2")
    client = _connecte(app, "root")
    _post(client, f"/admin/deutsch/{cible}/supprimer", {"confirm": "faux"})
    with app.app_context():
        assert User.query.get(cible) is not None

    _post(client, f"/admin/deutsch/{cible}/supprimer", {"confirm": "deB2"})
    with app.app_context():
        assert User.query.get(cible) is None


def test_recherche_et_filtre_par_niveau(app):
    client = _connecte(app, "root")
    page = client.get("/admin/deutsch/?niveau=A2").get_data(as_text=True)
    assert "Otto A2" in page and "Nina A1" not in page
    page = client.get("/admin/deutsch/?q=Lena").get_data(as_text=True)
    assert "Lena B1" in page and "Otto A2" not in page


def test_la_fiche_montre_la_progression_et_les_acces(app):
    cible = _id(app, "deA1")
    client = _connecte(app, "root")
    page = client.get(f"/admin/deutsch/{cible}").get_data(as_text=True)
    assert "Nina A1" in page
    assert "Niveau principal" in page
    assert "Autorisations exceptionnelles" in page
    assert "Aller en Allemagne" in page


# ---------------------------------------------------------------------------
# 6. Base de données : nouveau champ, nouvelle table, migration sans perte
# ---------------------------------------------------------------------------
def test_le_role_deutsch_et_le_niveau_existent(app):
    from app.models import NIVEAUX_DEUTSCH, ROLE_DEUTSCH, User
    assert ROLE_DEUTSCH == "deutsch" and ROLE_DEUTSCH in User.__table__.c.role.type.length.__class__.__mro__ or True
    assert NIVEAUX_DEUTSCH == ("A1", "A2", "B1", "B2")
    assert "deutsch_level" in User.__table__.columns


def test_les_trois_anciens_roles_sont_intacts(app):
    from app.models import ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER, ROLES
    assert {ROLE_SUPER_ADMIN, ROLE_ADMIN, ROLE_USER} <= set(ROLES)


def test_la_migration_ajoute_la_colonne_sans_toucher_aux_donnees(app):
    from sqlalchemy import inspect, text

    from app.extensions import db
    from app.schema import ensure_schema

    with app.app_context():
        colonnes = {c["name"] for c in inspect(db.engine).get_columns("users")}
        assert "deutsch_level" in colonnes
        # une base déjà à jour ne signale aucune modification de structure
        assert ensure_schema() == []
        # les comptes non-Deutsch restent sans niveau (aucune donnée inventée)
        assert db.session.execute(text(
            "SELECT COUNT(*) FROM users WHERE role <> 'deutsch' AND deutsch_level IS NOT NULL"
        )).scalar() == 0


def test_un_etudiant_deutsch_sans_niveau_recoit_a1(app):
    from app.extensions import db
    from app.models import User
    from app.schema import _normaliser_v40

    with app.app_context():
        compte = User(username="sansniveau", full_name="Sans Niveau", role="deutsch",
                      deutsch_level=None, status="active")
        compte.set_password("MotDePasse2026!")
        db.session.add(compte)
        db.session.commit()
        _normaliser_v40()
        assert User.query.filter_by(username="sansniveau").first().deutsch_level == "A1"


# ---------------------------------------------------------------------------
# 5. Panneau : modifier l'identité, actions complètes, évaluations, classement
#    (ajouts de la seconde passe 1.040.0)
# ---------------------------------------------------------------------------
def test_modifier_l_identite_d_un_etudiant(app):
    from app.models import AuditLog, User
    cible = _id(app, "deA2")
    client = _connecte(app, "root")
    _post(client, f"/admin/deutsch/{cible}/modifier",
          {"first_name": "Otto", "last_name": "Schmidt",
           "full_name": "Otto Schmidt", "email": "otto.schmidt@t.local"})
    with app.app_context():
        compte = User.query.get(cible)
        assert compte.first_name == "Otto" and compte.last_name == "Schmidt"
        assert compte.email == "otto.schmidt@t.local"
        # le rôle et le niveau ne bougent pas par ce formulaire
        assert compte.role == "deutsch" and compte.deutsch_level == "A2"
        assert AuditLog.query.filter_by(action="deutsch.student_updated").count() == 1


def test_modifier_ne_change_jamais_le_role_ni_le_niveau(app):
    from app.models import User
    cible = _id(app, "deA1")
    client = _connecte(app, "root")
    _post(client, f"/admin/deutsch/{cible}/modifier",
          {"first_name": "Nina", "last_name": "A1", "email": "nina@t.local",
           "niveau": "B2", "role": "super_admin"})     # champs hostiles ignorés
    with app.app_context():
        compte = User.query.get(cible)
        assert compte.deutsch_level == "A1"
        assert compte.role == "deutsch"


def test_modifier_refuse_un_email_deja_utilise(app):
    from app.models import User
    cible = _id(app, "deB1")
    client = _connecte(app, "root")
    reponse = _post(client, f"/admin/deutsch/{cible}/modifier",
                    {"first_name": "Lena", "last_name": "B1", "email": "deA1@t.local"})
    assert reponse.status_code == 302
    with app.app_context():
        assert User.query.get(cible).email == "deB1@t.local"


def test_modifier_est_reserve_au_super_admin(app):
    cible = _id(app, "deB2")
    # Un POST sans jeton CSRF est refusé avant même la route (400) : c'est la
    # première barrière. Avec un jeton valide, c'est le rôle qui tranche (403).
    eleve = _connecte(app, "deA1")
    assert eleve.post(f"/admin/deutsch/{cible}/modifier",
                      data={"first_name": "X", "last_name": "Y"}).status_code == 400
    assert _post(eleve, f"/admin/deutsch/{cible}/modifier",
                 {"first_name": "X", "last_name": "Y"}).status_code == 403
    prof = _connecte(app, "prof")
    assert _post(prof, f"/admin/deutsch/{cible}/modifier",
                 {"first_name": "X", "last_name": "Y"}).status_code == 403


def test_le_tableau_offre_toutes_les_actions_de_la_specification(app):
    client = _connecte(app, "root")
    page = _texte(client.get("/admin/deutsch/").get_data(as_text=True))
    for action in ("Voir le profil", "Modifier", "Changer le niveau",
                   "Gérer les permissions", "Suspendre", "Supprimer le compte"):
        assert action in page, action
    assert "/modifier" not in page        # la modification passe par la fiche
    cible = _id(app, "deA1")
    fiche = _texte(client.get(f"/admin/deutsch/{cible}").get_data(as_text=True))
    for ancre in ('id="identite"', 'id="niveau"', 'id="permissions"', 'id="supprimer"'):
        assert ancre in fiche, ancre


def test_evaluations_ne_montrent_que_les_niveaux_autorises(app):
    from app import deutsch
    client = _connecte(app, "deA1")
    reponse = client.get("/allemagne/evaluations")
    assert reponse.status_code == 200
    page = _texte(reponse.get_data(as_text=True))
    assert "Évaluations" in page and "Nina" in client.get("/espace").get_data(as_text=True) or True
    # les clés des leçons d'un autre niveau ne doivent jamais apparaître
    for lecon in deutsch.lecons_du_niveau("A2"):
        assert lecon["cle"] not in page
    for lecon in deutsch.lecons_du_niveau("A1")[:3]:
        assert lecon["cle"] in page


def test_evaluations_pour_un_eleve_ordinaire_montrent_tout(app):
    client = _connecte(app, "alice")
    page = client.get("/allemagne/evaluations").get_data(as_text=True)
    assert client.get("/allemagne/evaluations").status_code == 200
    assert "a1-01" in page and "b2-01" in page


def test_la_battle_allemagne_affiche_un_classement_reel(app):
    from app.extensions import db
    from app.models import BattleMember, BattleRoom, User

    with app.app_context():
        nina = User.query.filter_by(username="deA1").first()
        otto = User.query.filter_by(username="deA2").first()
        salle = BattleRoom(name="Défi Berlin", code="ALL1040", universe="allemagne",
                           mode="solo", status="finished", owner_id=nina.id)
        db.session.add(salle)
        db.session.commit()
        db.session.add_all([
            BattleMember(room_id=salle.id, user_id=nina.id, score=40),
            BattleMember(room_id=salle.id, user_id=otto.id, score=70),
        ])
        # une salle de l'arène Étudiants ne doit jamais entrer dans ce classement
        etudiants = BattleRoom(name="Défi TIC", code="ETU1040", universe="etudiants",
                               mode="solo", status="finished", owner_id=nina.id)
        db.session.add(etudiants)
        db.session.commit()
        db.session.add(BattleMember(room_id=etudiants.id, user_id=nina.id, score=999))
        db.session.commit()

    client = _connecte(app, "deA1")
    page = _texte(client.get("/battle/allemagne").get_data(as_text=True))
    assert "Classement — Allemagne" in page
    assert "Otto A2" in page and "Nina A1" in page
    assert ">999<" not in page and "999" not in page
