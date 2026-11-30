# -*- coding: utf-8 -*-
"""V3.3 — Les niveaux scolaires (6ème → Terminale) et leurs propres cours.

Demandes du fondateur (30/10/2026) :

> « Il y a aussi des cours de 6eme à Terminale pour les élèves, chacun à son
>   propre Niveau, donc effacer les 3 niveaux débutant, intermédiaire et avancé,
>   changer les en 6eme jusqu'à Terminale. »
> « Chaque niveau a ses propres leçons, chaque niveau ne trouve pas et ne peut
>   pas accéder aux autres leçons des autres niveaux. Ça aussi c'est le super
>   administrateur et administrateur qui est responsable de l'ajout des niveaux
>   des étudiants. »
> « ajouter bouton discuter et voir le profil sur Tous les personnes trouvées
>   dans l'onglet Utilisateurs En Ligne. »

Ce que la suite vérifie :

1. les 3 anciens niveaux ne sont plus proposés, les 7 niveaux scolaires le sont ;
2. un élève ne **trouve** pas les cours d'un autre niveau (catalogue, exercices,
   examens, tableau de bord, progression) ;
3. un élève ne peut pas y **accéder** par URL (403 + trace d'audit) ;
4. le personnel (professeur, fondateur) garde la vue complète ;
5. l'administrateur **et** le super administrateur attribuent le niveau, un
   élève à la fois ou plusieurs d'un coup ; un élève ne peut pas le faire ;
6. aucune donnée n'est perdue : les cours créés avant la V3.3 restent ouverts à
   tous (« Tous niveaux »).
"""
from __future__ import annotations

import re

import pytest

from app import create_app
from app.extensions import db
from app.levels import (
    level_choices, may_study, module_level_choices, restrict_modules, student_level,
)
from app.models import (
    Attempt, Exercise, Lesson, Module, User, SCHOOL_LEVELS, LEGACY_LEVELS,
    ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER, normalize_level,
)


# --------------------------------------------------------------------------- #
# Outils
# --------------------------------------------------------------------------- #
@pytest.fixture()
def v_app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


def _utilisateur(app, username, role, full_name=None, password="MotDePasse2026!",
                 study_level="", subject_id=None):
    with app.app_context():
        u = User(username=username, full_name=full_name or username.title(), role=role,
                 status="active", must_change_password=False, study_level=study_level,
                 professor_subject_id=subject_id)
        u.set_password(password)
        db.session.add(u)
        db.session.commit()
        return u.id


def _module(app, titre, slug, niveau="", publie=True):
    with app.app_context():
        m = Module(title=titre, slug=slug, summary="", level=niveau,
                   status="published" if publie else "draft", order_index=1)
        db.session.add(m)
        db.session.commit()
        return m.id


def _lecon(app, module_id, titre):
    with app.app_context():
        l = Lesson(module_id=module_id, title=titre, content="Contenu pédagogique",
                   published=True, order_index=1)
        db.session.add(l)
        db.session.commit()
        return l.id


def _exercice(app, module_id, titre, kind="exercise"):
    with app.app_context():
        e = Exercise(module_id=module_id, title=titre, kind=kind, published=True,
                     duration_minutes=30, pass_score=50)
        db.session.add(e)
        db.session.commit()
        return e.id


def _texte(reponse) -> str:
    return reponse.get_data(as_text=True).replace("&#39;", "'").replace("&#x27;", "'")


def _csrf(client, path):
    client.get(path)
    with client.session_transaction() as sess:
        return sess.get("csrf_token") or ""


def _connexion(app, identifiant, motdepasse="MotDePasse2026!"):
    client = app.test_client()
    client.post("/auth/connexion", data={"csrf_token": _csrf(client, "/auth/connexion"),
                                         "identifier": identifiant, "password": motdepasse})
    return client


def _monde(app):
    """Un fondateur, un professeur, trois élèves, un cours par niveau."""
    fondateur = _utilisateur(app, "Aupairworld Mada", ROLE_SUPER_ADMIN, "Fondateur Aupairworld Mada")
    prof = _utilisateur(app, "prof.tic", ROLE_ADMIN, "Professeur TIC")
    eleve_6 = _utilisateur(app, "eleve.sixieme", ROLE_USER, "Élève Sixième", study_level="6ème")
    eleve_tle = _utilisateur(app, "eleve.terminale", ROLE_USER, "Élève Terminale",
                             study_level="Terminale")
    sans = _utilisateur(app, "eleve.sans.niveau", ROLE_USER, "Élève Sans Niveau")
    m6 = _module(app, "Cours de 6ème", "cours-6", "6ème")
    mtle = _module(app, "Cours de Terminale", "cours-tle", "Terminale")
    mtous = _module(app, "Cours ouvert à tous", "cours-tous", "")
    mherite = _module(app, "Cours d'avant la V3.3", "cours-herite", "débutant")
    l6 = _lecon(app, m6, "Leçon sixieme")
    ltle = _lecon(app, mtle, "Leçon terminale")
    e6 = _exercice(app, m6, "Exercice sixieme")
    etle = _exercice(app, mtle, "Exercice terminale")
    ex6 = _exercice(app, m6, "Examen sixieme", kind="exam")
    extle = _exercice(app, mtle, "Examen terminale", kind="exam")
    return {"fondateur": fondateur, "prof": prof, "eleve_6": eleve_6,
            "eleve_tle": eleve_tle, "sans": sans,
            "m6": m6, "mtle": mtle, "mtous": mtous, "mherite": mherite,
            "l6": l6, "ltle": ltle, "e6": e6, "etle": etle, "ex6": ex6, "extle": extle}


# --------------------------------------------------------------------------- #
# 1. La liste des niveaux
# --------------------------------------------------------------------------- #
def test_les_sept_niveaux_scolaires_remplacent_les_trois_anciens():
    assert SCHOOL_LEVELS == ("6ème", "5ème", "4ème", "3ème", "2nde", "1ère", "Terminale")
    for ancien in ("débutant", "intermédiaire", "avancé"):
        assert ancien in LEGACY_LEVELS
        assert ancien not in SCHOOL_LEVELS


def test_normalize_level():
    assert normalize_level("6ème") == "6ème"
    assert normalize_level("  6ème  ") == "6ème"
    assert normalize_level("6eme") == "6ème"      # tolérance de saisie
    assert normalize_level("débutant") == ""      # ancien niveau = tous niveaux
    assert normalize_level(None) == ""


def test_choices_ne_proposent_plus_les_anciens_niveaux():
    assert level_choices("") == list(SCHOOL_LEVELS)
    assert "débutant" not in level_choices("")
    # une ancienne valeur reste modifiable au lieu de disparaître
    assert level_choices("Licence 1")[-1] == "Licence 1"
    libelles = [libelle for _, libelle in module_level_choices("débutant")]
    assert libelles[0] == "Tous niveaux"
    assert "débutant (ancien niveau)" in libelles
    assert "6ème" in libelles


def test_module_sans_niveau_est_ouvert_a_tous(v_app):
    monde = _monde(v_app)
    with v_app.app_context():
        m = db.session.get(Module, monde["mtous"])
        herite = db.session.get(Module, monde["mherite"])
        assert m.level_label == "Tous niveaux"
        assert m.is_open_to("6ème") and m.is_open_to("Terminale") and m.is_open_to("")
        assert herite.level_key == "" and herite.level_label == "Tous niveaux"
        assert herite.is_open_to("Terminale")


# --------------------------------------------------------------------------- #
# 2. La règle d'accès
# --------------------------------------------------------------------------- #
def test_may_study_respecte_le_niveau(v_app):
    monde = _monde(v_app)
    with v_app.app_context():
        six = db.session.get(User, monde["eleve_6"])
        tle = db.session.get(User, monde["eleve_tle"])
        sans = db.session.get(User, monde["sans"])
        assert student_level(six) == "6ème"
        assert may_study(six, db.session.get(Module, monde["m6"])) is True
        assert may_study(six, db.session.get(Module, monde["mtle"])) is False
        assert may_study(tle, db.session.get(Module, monde["m6"])) is False
        assert may_study(sans, db.session.get(Module, monde["mtous"])) is True
        assert may_study(sans, db.session.get(Module, monde["m6"])) is False


def test_un_exercice_sans_cours_reste_ouvert_a_tous(v_app):
    """Anciennes données : un examen sans module n'appartient à aucun niveau."""
    monde = _monde(v_app)
    with v_app.app_context():
        orphelin = Exercise(title="Examen orphelin", kind="exam", published=True,
                            duration_minutes=30, pass_score=50)
        db.session.add(orphelin)
        db.session.commit()
        six = db.session.get(User, monde["eleve_6"])
        assert may_study(six, orphelin.module) is True
        assert may_study(six, None) is True


def test_le_personnel_voit_tous_les_cours(v_app):
    monde = _monde(v_app)
    with v_app.app_context():
        prof = db.session.get(User, monde["prof"])
        fondateur = db.session.get(User, monde["fondateur"])
        for qui in (prof, fondateur):
            ids = {m.id for m in restrict_modules(Module.query, qui).all()}
            assert ids == {monde["m6"], monde["mtle"], monde["mtous"], monde["mherite"]}


def test_restrict_modules_filtre_en_sql(v_app):
    monde = _monde(v_app)
    with v_app.app_context():
        six = db.session.get(User, monde["eleve_6"])
        ids = {m.id for m in restrict_modules(Module.query, six).all()}
        assert monde["m6"] in ids and monde["mtous"] in ids and monde["mherite"] in ids
        assert monde["mtle"] not in ids


# --------------------------------------------------------------------------- #
# 3. Ce que l'élève trouve (ou ne trouve pas) à l'écran
# --------------------------------------------------------------------------- #
def test_le_catalogue_ne_montre_que_son_niveau(v_app):
    _monde(v_app)
    client = _connexion(v_app, "eleve.sixieme")
    page = _texte(client.get("/cours"))
    assert "Cours de 6ème" in page
    assert "Cours de Terminale" not in page
    assert "Cours ouvert à tous" in page
    assert "Cours d'avant la V3.3" in page      # hérité → tous niveaux, rien n'est perdu


def test_le_catalogue_annonce_le_niveau_de_leleve(v_app):
    _monde(v_app)
    client = _connexion(v_app, "eleve.sixieme")
    page = _texte(client.get("/cours"))
    assert "Cours de <strong>6ème</strong>" in page


def test_eleve_sans_niveau_ne_voit_que_les_cours_ouverts(v_app):
    _monde(v_app)
    client = _connexion(v_app, "eleve.sans.niveau")
    page = _texte(client.get("/cours"))
    assert "n'est pas encore renseigné" in page
    assert "Cours ouvert à tous" in page
    assert "Cours de Terminale" not in page
    assert "Cours de 6ème" not in page


def test_acces_direct_a_un_cours_dun_autre_niveau_est_refuse(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "eleve.sixieme")
    reponse = client.get("/cours/cours-tle")
    assert reponse.status_code == 403
    reponse = client.get(f"/cours/cours-tle/lecon/{monde['ltle']}")
    assert reponse.status_code == 403


def test_lacces_refuse_est_trace(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "eleve.sixieme")
    client.get(f"/cours/cours-tle/lecon/{monde['ltle']}")
    with v_app.app_context():
        from app.models import AuditLog
        n = AuditLog.query.filter_by(action="access.denied").count()
        assert n >= 1


def test_le_cours_de_son_niveau_souvre(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "eleve.sixieme")
    assert client.get("/cours/cours-6").status_code == 200
    assert client.get(f"/cours/cours-6/lecon/{monde['l6']}").status_code == 200


def test_les_exercices_et_examens_suivent_le_niveau(v_app):
    _monde(v_app)
    client = _connexion(v_app, "eleve.sixieme")
    page = _texte(client.get("/exercices"))
    assert "Exercice sixieme" in page
    assert "Exercice terminale" not in page
    page = _texte(client.get("/examens"))
    assert "Examen sixieme" in page
    assert "Examen terminale" not in page


def test_demarrer_un_examen_dun_autre_niveau_est_refuse(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "eleve.sixieme")
    csrf = _csrf(client, "/examens")
    reponse = client.post(f"/examens/{monde['extle']}/commencer", data={"csrf_token": csrf})
    assert reponse.status_code == 403


def test_le_tableau_de_bord_et_la_progression_suivent_le_niveau(v_app):
    _monde(v_app)
    client = _connexion(v_app, "eleve.sixieme")
    page = _texte(client.get("/espace"))
    assert "Cours de Terminale" not in page and "6ème" in page   # son niveau rappelé
    assert "Cours de Terminale" not in _texte(client.get("/ma-progression"))


def test_le_tableau_de_bord_avertit_un_eleve_sans_niveau(v_app):
    _monde(v_app)
    client = _connexion(v_app, "eleve.sans.niveau")
    page = _texte(client.get("/espace"))
    assert "Votre niveau n'est pas encore renseigné" in page


def test_le_professeur_voit_encore_tout(v_app):
    """Le personnel n'est jamais bloqué par un niveau (contrôle serveur)."""
    monde = _monde(v_app)
    client = _connexion(v_app, "prof.tic")
    for slug in ("cours-6", "cours-tle", "cours-tous", "cours-herite"):
        assert client.get(f"/cours/{slug}").status_code == 200
    fondateur = _connexion(v_app, "Aupairworld Mada")
    page = _texte(fondateur.get("/admin/modules"))
    assert "Cours de 6ème" in page and "Cours de Terminale" in page


# --------------------------------------------------------------------------- #
# 4. Le niveau des élèves : super administrateur et administrateur
# --------------------------------------------------------------------------- #
def test_lecadran_des_niveaux_existe_pour_les_deux(v_app):
    _monde(v_app)
    for compte in ("Aupairworld Mada", "prof.tic"):
        client = _connexion(v_app, compte)
        reponse = client.get("/admin/niveaux")
        assert reponse.status_code == 200
        page = _texte(reponse)
        assert "Niveaux des élèves" in page
        for niveau in SCHOOL_LEVELS:
            assert niveau in page


def test_un_eleve_ne_peut_pas_ouvrir_lecran_des_niveaux(v_app):
    _monde(v_app)
    client = _connexion(v_app, "eleve.sixieme")
    assert client.get("/admin/niveaux").status_code in (302, 403)


def test_ladministrateur_attribue_un_niveau(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "prof.tic")
    csrf = _csrf(client, "/admin/niveaux")
    reponse = client.post("/admin/niveaux/affecter",
                          data={"csrf_token": csrf, "user_id": monde["sans"],
                                "level": "4ème"})
    assert reponse.status_code == 302
    with v_app.app_context():
        assert db.session.get(User, monde["sans"]).study_level == "4ème"


def test_affectation_groupee(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "Aupairworld Mada")
    csrf = _csrf(client, "/admin/niveaux")
    client.post("/admin/niveaux/affecter",
                data={"csrf_token": csrf, "level": "2nde",
                      "user_ids": [monde["eleve_6"], monde["eleve_tle"]]})
    with v_app.app_context():
        assert db.session.get(User, monde["eleve_6"]).study_level == "2nde"
        assert db.session.get(User, monde["eleve_tle"]).study_level == "2nde"


def test_un_niveau_hors_liste_est_refuse(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "prof.tic")
    csrf = _csrf(client, "/admin/niveaux")
    client.post("/admin/niveaux/affecter",
                data={"csrf_token": csrf, "user_id": monde["sans"], "level": "Licence 9"})
    with v_app.app_context():
        assert db.session.get(User, monde["sans"]).study_level == ""


def test_un_eleve_nepeut_pas_sattribuer_un_niveau(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "eleve.sixieme")
    csrf = _csrf(client, "/cours")
    reponse = client.post("/admin/niveaux/affecter",
                          data={"csrf_token": csrf, "user_id": monde["eleve_6"],
                                "level": "Terminale"})
    assert reponse.status_code in (302, 403)
    with v_app.app_context():
        assert db.session.get(User, monde["eleve_6"]).study_level == "6ème"


def test_le_niveau_change_immediatement_les_cours_visibles(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "Aupairworld Mada")
    csrf = _csrf(client, "/admin/niveaux")
    client.post("/admin/niveaux/affecter",
                data={"csrf_token": csrf, "user_id": monde["eleve_6"], "level": "Terminale"})
    eleve = _connexion(v_app, "eleve.sixieme")
    page = _texte(eleve.get("/cours"))
    assert "Cours de Terminale" in page
    assert "Cours de 6ème" not in page


# --------------------------------------------------------------------------- #
# 5. Les formulaires de cours proposent les niveaux scolaires
# --------------------------------------------------------------------------- #
def test_le_formulaire_du_cours_propose_les_sept_niveaux(v_app):
    _monde(v_app)
    client = _connexion(v_app, "Aupairworld Mada")     # création de cours = fondateur (V3.1)
    page = _texte(client.get("/admin/cours/ajouter"))
    assert 'id="level"' in page
    for niveau in SCHOOL_LEVELS:
        assert f'value="{niveau}"' in page
    assert 'value="débutant"' not in page


def test_creation_dun_cours_de_terminale(v_app):
    _monde(v_app)
    client = _connexion(v_app, "Aupairworld Mada")
    csrf = _csrf(client, "/admin/cours/ajouter")
    with v_app.app_context():
        from app.models import Subject
        matiere = Subject.query.first()
        assert matiere is not None
        matiere_id = matiere.id
    client.post("/admin/cours/ajouter",
                data={"csrf_token": csrf, "title": "NSI Terminale", "level": "Terminale",
                      "subject_id": matiere_id, "published": "1"})
    with v_app.app_context():
        m = Module.query.filter_by(title="NSI Terminale").first()
        assert m is not None and m.level == "Terminale"


def test_modifier_le_niveau_dun_cours(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "Aupairworld Mada")
    csrf = _csrf(client, f"/admin/modules/{monde['m6']}/modifier")
    client.post(f"/admin/modules/{monde['m6']}/modifier",
                data={"csrf_token": csrf, "title": "Cours de 6ème", "level": "5ème",
                      "status": "published"})
    with v_app.app_context():
        assert db.session.get(Module, monde["m6"]).level == "5ème"


# --------------------------------------------------------------------------- #
# 6. Utilisateurs en ligne : « Discuter » et « Voir le profil »
# --------------------------------------------------------------------------- #
def test_les_boutons_discuter_et_profil_sont_sur_la_page(v_app):
    _monde(v_app)
    client = _connexion(v_app, "eleve.sixieme")
    page = _texte(client.get("/utilisateurs-en-ligne"))
    assert "Discuter" in page
    assert "Voir le profil" in page
    assert "/membre/" in page
    assert "dm:" in page


def test_la_fiche_publique_dun_membre(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "eleve.sixieme")
    reponse = client.get("/membre/eleve.terminale")
    assert reponse.status_code == 200
    page = _texte(reponse)
    assert "Élève Terminale" in page
    assert "Terminale" in page              # son niveau
    # V3.3 build 01 : autre classe → pas de message privé, une explication
    assert "réservés aux élèves de la même classe" in page


def test_la_fiche_publique_ne_montre_pas_lemail(v_app):
    monde = _monde(v_app)
    with v_app.app_context():
        u = db.session.get(User, monde["eleve_tle"])
        u.email = "prive@exemple.mg"
        db.session.commit()
    client = _connexion(v_app, "eleve.sixieme")
    page = _texte(client.get("/membre/eleve.terminale"))
    assert "prive@exemple.mg" not in page


def test_mon_propre_profil_redirige_vers_mon_espace(v_app):
    _monde(v_app)
    client = _connexion(v_app, "eleve.sixieme")
    reponse = client.get("/membre/eleve.sixieme")
    assert reponse.status_code == 302
    assert "/mon-profil" in reponse.headers["Location"]


def test_membre_inconnu_404(v_app):
    _monde(v_app)
    client = _connexion(v_app, "eleve.sixieme")
    assert client.get("/membre/personne.inexistante").status_code == 404


def test_le_bouton_discuter_ouvre_une_conversation_privee(v_app):
    """Deux élèves de la même classe discutent en privé (V3.3 build 01)."""
    monde = _monde(v_app)
    with v_app.app_context():
        # même niveau et même groupe : c'est la définition d'une même classe
        for username in ("eleve.sixieme", "eleve.terminale"):
            u = User.query.filter_by(username=username).first()
            u.study_level = "4ème"
            u.class_group = 1
        db.session.commit()
        a, b = monde["eleve_6"], monde["eleve_tle"]
    client = _connexion(v_app, "eleve.sixieme")
    salon = "dm:" + ":".join(str(i) for i in sorted((a, b)))
    reponse = client.get(f"/messages?room={salon}")
    assert reponse.status_code == 200
    assert "Élève Terminale" in _texte(reponse)
