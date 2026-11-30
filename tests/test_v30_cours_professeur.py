# -*- coding: utf-8 -*-
"""V3.0 — Chaque professeur ne voit et ne modifie que ses propres cours.

Demande du fondateur :

> « Administrateur est aussi des professeurs, et chaque professeur a ses propres
> cours. Chaque Administrateur ne voit que ses propres cours et peuvent modifier
> que ses propres cours (Ex : un Administrateur SVT ne peut pas voir les cours
> EPS). Administrateur voit que leur cours et leurs exercices. Modifier aussi la
> progression dans l'administrateur consiste seulement son cours et aussi dans
> les résultats des élèves seulement par rapport à ses cours, l'examen c'est
> l'examen de son cours donc éliminé ou effacé tous ce qui ne le concerne pas. »

Ce que ces tests vérifient réellement :

1. deux professeurs de matières différentes ne voient pas les cours l'un de l'autre ;
2. le fondateur, lui, voit tout et peut confier un cours à un professeur ;
3. les exercices, leçons et ressources suivent le cours : ni lecture, ni
   modification, ni suppression hors de ses cours (403 côté serveur) ;
4. la progression et les résultats ne comptent que les cours du professeur ;
5. les examens affichés sont ceux de ses cours ;
6. un professeur sans cours obtient des pages vides, sans erreur.
"""
from __future__ import annotations

import pytest

from app import create_app
from app.extensions import db
from app.models import (Attempt, AuditLog, Exercise, Lesson, Module, Question, Option,
                        Subject, User, ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER)


@pytest.fixture()
def v_app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


# --------------------------------------------------------------------------- #
# Outils
# --------------------------------------------------------------------------- #
def _utilisateur(app, username, role, full_name=None, password="MotDePasse2026!"):
    with app.app_context():
        u = User(username=username, full_name=full_name or username.title(), role=role,
                 status="active", must_change_password=False)
        u.set_password(password)
        db.session.add(u)
        db.session.commit()
        return u.id


def _matiere(app, nom, slug, ordre=1):
    with app.app_context():
        s = Subject.query.filter_by(slug=slug).first()
        if s is None:
            s = Subject(name=nom, slug=slug, icon="book", order_index=ordre, is_active=True)
            db.session.add(s)
            db.session.commit()
        return s.id


def _cours(app, titre, slug, subject_id, prof_username, lecons=2):
    with app.app_context():
        prof = User.query.filter_by(username=prof_username).first()
        module = Module(title=titre, slug=slug, subject_id=subject_id, status="published",
                        order_index=1, estimated_minutes=30, created_by=prof.id)
        db.session.add(module)
        db.session.flush()
        for index in range(1, lecons + 1):
            db.session.add(Lesson(module_id=module.id, title=f"{titre} — leçon {index}",
                                  content="Contenu", order_index=index, published=True))
        db.session.commit()
        return module.id


def _exercice(app, titre, module_id, kind="exercise", term=""):
    with app.app_context():
        e = Exercise(module_id=module_id, title=titre, kind=kind, term=term, published=True,
                     pass_score=50, duration_minutes=20)
        db.session.add(e)
        db.session.flush()
        question = Question(exercise_id=e.id, text=f"Question de {titre}", points=1, order_index=1)
        db.session.add(question)
        db.session.flush()
        for rang in range(4):
            db.session.add(Option(question_id=question.id, text=f"Option {rang}",
                                  is_correct=(rang == 0), order_index=rang))
        db.session.commit()
        return e.id


def _copie(app, username, exercise_id, score=15, maximum=20, status="submitted"):
    with app.app_context():
        eleve = User.query.filter_by(username=username).first()
        db.session.add(Attempt(user_id=eleve.id, exercise_id=exercise_id, score=score,
                               max_score=maximum, status=status))
        db.session.commit()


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
    """Deux professeurs, deux matières, deux cours, deux exercices, un élève."""
    _utilisateur(app, "Aupairworld Mada", ROLE_SUPER_ADMIN, "Fondateur Aupairworld Mada")
    _utilisateur(app, "prof.svt", ROLE_ADMIN, "Professeur SVT")
    _utilisateur(app, "prof.eps", ROLE_ADMIN, "Professeur EPS")
    _utilisateur(app, "apprenant", ROLE_USER, "Apprenant Test")
    svt = _matiere(app, "SVT", "svt", 1)
    eps = _matiere(app, "EPS", "eps", 2)
    cours_svt = _cours(app, "La cellule et le vivant", "svt-cellule", svt, "prof.svt", lecons=3)
    cours_eps = _cours(app, "Athlétisme et endurance", "eps-athletisme", eps, "prof.eps", lecons=1)
    exo_svt = _exercice(app, "Quiz cellule", cours_svt)
    exo_eps = _exercice(app, "Quiz endurance", cours_eps)
    examen_svt = _exercice(app, "Examen SVT T1", cours_svt, kind="exam", term="T1")
    examen_eps = _exercice(app, "Examen EPS T1", cours_eps, kind="exam", term="T1")
    _copie(app, "apprenant", exo_svt, score=18, maximum=20)
    _copie(app, "apprenant", exo_eps, score=4, maximum=20)
    _copie(app, "apprenant", examen_svt, score=16, maximum=20)
    _copie(app, "apprenant", examen_eps, score=2, maximum=20)
    return {"svt": cours_svt, "eps": cours_eps, "exo_svt": exo_svt, "exo_eps": exo_eps,
            "examen_svt": examen_svt, "examen_eps": examen_eps}


# --------------------------------------------------------------------------- #
# 1. Chacun ne voit que ses cours
# --------------------------------------------------------------------------- #
def test_un_professeur_ne_voit_que_ses_cours(v_app):
    ids = _monde(v_app)
    page = _connexion(v_app, "prof.svt").get("/admin/modules").get_data(as_text=True)

    assert "La cellule et le vivant" in page
    assert "Athlétisme et endurance" not in page, "les cours d'un autre professeur ne s'affichent pas"
    assert "les vôtres uniquement" in page


def test_le_fondateur_voit_tous_les_cours_et_leur_responsable(v_app):
    _monde(v_app)
    page = _connexion(v_app, "Aupairworld Mada").get("/admin/modules").get_data(as_text=True)

    assert "La cellule et le vivant" in page
    assert "Athlétisme et endurance" in page
    assert "Responsable" in page
    assert "Professeur SVT" in page and "Professeur EPS" in page


def test_la_fiche_d_un_cours_etranger_est_refusee(v_app):
    ids = _monde(v_app)
    client = _connexion(v_app, "prof.svt")

    assert client.get(f"/admin/modules/{ids['svt']}/modifier").status_code == 200
    assert client.get(f"/admin/modules/{ids['eps']}/modifier").status_code == 403


def test_modifier_publier_supprimer_un_cours_etranger_est_refuse(v_app):
    ids = _monde(v_app)
    client = _connexion(v_app, "prof.eps")

    statut = client.post(f"/admin/modules/{ids['svt']}/statut",
                         data={"csrf_token": _csrf(client, "/admin/modules"), "status": "draft"})
    assert statut.status_code == 403
    suppr = client.post(f"/admin/modules/{ids['svt']}/supprimer",
                        data={"csrf_token": _csrf(client, "/admin/modules")})
    assert suppr.status_code == 403

    with v_app.app_context():
        module = db.session.get(Module, ids["svt"])
        assert module is not None, "le cours d'un autre professeur n'est jamais supprimé"
        assert module.status == "published", "son statut n'est jamais changé"


def test_lecons_et_ressources_suivent_le_cours(v_app):
    ids = _monde(v_app)
    client = _connexion(v_app, "prof.svt")

    refus = client.post(f"/admin/modules/{ids['eps']}/lecons/nouvelle",
                        data={"csrf_token": _csrf(client, "/admin/modules"), "title": "Leçon pirate"})
    assert refus.status_code == 403

    with v_app.app_context():
        lecon_eps = Lesson.query.filter_by(module_id=ids["eps"]).first().id
    assert client.get(f"/admin/lecons/{lecon_eps}/modifier").status_code == 403
    assert client.post(f"/admin/lecons/{lecon_eps}/supprimer",
                       data={"csrf_token": _csrf(client, "/admin/modules")}).status_code == 403

    with v_app.app_context():
        assert Lesson.query.filter_by(module_id=ids["eps"]).count() == 1, "la leçon n'a pas bougé"


# --------------------------------------------------------------------------- #
# 2. Exercices et examens
# --------------------------------------------------------------------------- #
def test_un_professeur_ne_voit_que_ses_exercices(v_app):
    ids = _monde(v_app)
    page = _connexion(v_app, "prof.svt").get("/admin/exercices").get_data(as_text=True)

    assert "Quiz cellule" in page and "Examen SVT T1" in page
    assert "Quiz endurance" not in page and "Examen EPS T1" not in page


def test_on_ne_modifie_pas_l_exercice_d_un_autre(v_app):
    ids = _monde(v_app)
    client = _connexion(v_app, "prof.svt")

    assert client.get(f"/admin/exercices/{ids['exo_svt']}/modifier").status_code == 200
    assert client.get(f"/admin/exercices/{ids['exo_eps']}/modifier").status_code == 403
    assert client.post(f"/admin/exercices/{ids['exo_eps']}/supprimer",
                       data={"csrf_token": _csrf(client, "/admin/exercices")}).status_code == 403

    with v_app.app_context():
        assert db.session.get(Exercise, ids["exo_eps"]) is not None


def test_un_professeur_ne_cree_pas_d_exercice_dans_le_cours_d_un_autre(v_app):
    ids = _monde(v_app)
    client = _connexion(v_app, "prof.svt")
    reponse = client.post("/admin/exercices/nouveau",
                          data={"csrf_token": _csrf(client, "/admin/exercices"),
                                "title": "Exercice intrus", "module_id": ids["eps"]},
                          follow_redirects=True)

    assert reponse.status_code == 200
    assert "pas le vôtre" in reponse.get_data(as_text=True), "message clair, sans création"
    with v_app.app_context():
        assert Exercise.query.filter_by(title="Exercice intrus").first() is None
        # et dans son propre cours, cela fonctionne
    client.post("/admin/exercices/nouveau",
                data={"csrf_token": _csrf(client, "/admin/exercices"),
                      "title": "Exercice maison", "module_id": ids["svt"]})
    with v_app.app_context():
        assert Exercise.query.filter_by(title="Exercice maison").first() is not None


def test_questions_verrouillees_hors_de_ses_cours(v_app):
    ids = _monde(v_app)
    client = _connexion(v_app, "prof.svt")

    refus = client.post(f"/admin/exercices/{ids['exo_eps']}/questions",
                        data={"csrf_token": _csrf(client, "/admin/exercices"),
                              "text": "Question intrus", "option_1": "A", "option_2": "B",
                              "option_3": "C", "option_4": "D", "correct": "0"})
    assert refus.status_code == 403

    with v_app.app_context():
        assert Question.query.filter_by(text="Question intrus").first() is None


def test_les_examens_affiches_sont_ceux_de_ses_cours(v_app):
    ids = _monde(v_app)
    page_svt = _connexion(v_app, "prof.svt").get("/admin/examens").get_data(as_text=True)
    assert "Examen SVT T1" in page_svt
    assert "Examen EPS T1" not in page_svt

    page_eps = _connexion(v_app, "prof.eps").get("/admin/examens").get_data(as_text=True)
    assert "Examen EPS T1" in page_eps
    assert "Examen SVT T1" not in page_eps


# --------------------------------------------------------------------------- #
# 3. Progression et résultats limités aux siens
# --------------------------------------------------------------------------- #
def test_la_progression_ne_compte_que_ses_cours(v_app):
    _monde(v_app)
    page = _connexion(v_app, "prof.svt").get("/admin/progression").get_data(as_text=True)

    assert "La cellule et le vivant" in page
    assert "Athlétisme et endurance" not in page
    assert "3</" in page.replace(" ", ""), "3 leçons du cours SVT, pas les 4 de l'établissement"


def test_les_resultats_ne_comptent_que_ses_cours(v_app):
    from app.reports import student_rows

    _monde(v_app)
    with v_app.app_context():
        prof = User.query.filter_by(username="prof.svt").first()
        ids = {m.id for m in Module.query.filter_by(created_by=prof.id).all()}
        ligne = student_rows(module_ids=ids)[0]

    # 18/20 en exercice (90 %) et 16/20 à l'examen (80 %) → moyenne 85 % → 17,0/20.
    # Les copies EPS (4/20 et 2/20) ne comptent pas dans ce calcul.
    assert ligne["note"] == 17.0, f"note calculée : {ligne['note']}"
    assert ligne["exercises"] == 1 and ligne["exams"] == 1

    with v_app.app_context():
        assert student_rows()[0]["note"] < 17.0, "le fondateur, lui, voit la moyenne générale"


def test_la_fiche_eleve_et_le_bulletin_se_limitent_aux_cours(v_app):
    from app.reports import student_bulletin, student_report

    _monde(v_app)
    with v_app.app_context():
        prof = User.query.filter_by(username="prof.svt").first()
        eleve = User.query.filter_by(username="apprenant").first()
        ids = {m.id for m in Module.query.filter_by(created_by=prof.id).all()}
        rapport = student_report(eleve.id, module_ids=ids)
        bulletin = student_bulletin(eleve.id, module_ids=ids)

    matieres = {ligne["nom"] for ligne in bulletin["lignes"]}
    assert matieres == {"SVT"}, f"matières du bulletin : {matieres}"
    assert [m["module"].id for m in rapport["per_module"]] == sorted(ids) or \
        len(rapport["per_module"]) == 1


def test_la_vue_ensemble_des_cours_est_filtree(v_app):
    _monde(v_app)
    page = _connexion(v_app, "prof.eps").get("/admin/cours").get_data(as_text=True)

    assert "Athlétisme et endurance" in page
    assert "La cellule et le vivant" not in page


def test_le_tableau_de_bord_compte_ses_cours(v_app):
    _monde(v_app)
    page = _connexion(v_app, "prof.svt").get("/admin/").get_data(as_text=True)

    assert "Vos cours et vos élèves" in page
    assert "La cellule et le vivant" in page
    assert "Athlétisme et endurance" not in page


# --------------------------------------------------------------------------- #
# 4. Le fondateur confie un cours
# --------------------------------------------------------------------------- #
def test_le_fondateur_confie_un_cours_a_un_professeur(v_app):
    ids = _monde(v_app)
    fondateur = _connexion(v_app, "Aupairworld Mada")
    with v_app.app_context():
        prof_eps = User.query.filter_by(username="prof.eps").first().id

    page = fondateur.get(f"/admin/modules/{ids['svt']}/modifier")
    assert page.status_code == 200
    assert 'name="owner_id"' in page.get_data(as_text=True)

    reponse = fondateur.post(f"/admin/modules/{ids['svt']}/modifier",
                             data={"csrf_token": _csrf(fondateur, "/admin/modules"),
                                   "title": "La cellule et le vivant", "owner_id": prof_eps},
                             follow_redirects=True)
    assert reponse.status_code == 200

    # le professeur EPS récupère le cours, le professeur SVT le perd
    assert "La cellule et le vivant" in _connexion(v_app, "prof.eps").get("/admin/modules").get_data(as_text=True)
    assert "La cellule et le vivant" not in _connexion(v_app, "prof.svt").get("/admin/modules").get_data(as_text=True)
    with v_app.app_context():
        assert AuditLog.query.filter_by(action="module.owner").count() == 1


def test_un_professeur_ne_s_attribue_pas_le_cours_d_un_autre(v_app):
    ids = _monde(v_app)
    client = _connexion(v_app, "prof.eps")
    with v_app.app_context():
        prof_svt = User.query.filter_by(username="prof.svt").first().id

    client.post(f"/admin/modules/{ids['eps']}/modifier",
                data={"csrf_token": _csrf(client, "/admin/modules"),
                      "title": "Athlétisme et endurance", "owner_id": prof_svt})
    with v_app.app_context():
        prof_eps = User.query.filter_by(username="prof.eps").first().id
        assert db.session.get(Module, ids["eps"]).created_by == prof_eps, \
            "le champ « responsable » n'est écouté que pour le fondateur"


# --------------------------------------------------------------------------- #
# 5. Cas limites
# --------------------------------------------------------------------------- #
def test_un_professeur_sans_cours_obtient_des_pages_vides(v_app):
    _utilisateur(v_app, "prof.nouveau", ROLE_ADMIN, "Professeur Nouveau")
    _utilisateur(v_app, "apprenant", ROLE_USER)
    client = _connexion(v_app, "prof.nouveau")

    modules = client.get("/admin/modules")
    assert modules.status_code == 200
    assert "La cellule" not in modules.get_data(as_text=True)

    assert client.get("/admin/exercices").status_code == 200
    assert client.get("/admin/progression").status_code == 200
    assert client.get("/admin/").status_code == 200

    page_progression = client.get("/admin/progression").get_data(as_text=True)
    assert "Aucun" in page_progression or "0" in page_progression


def test_les_refus_sont_traces_dans_le_journal(v_app):
    ids = _monde(v_app)
    client = _connexion(v_app, "prof.svt")
    client.get(f"/admin/modules/{ids['eps']}/modifier")

    with v_app.app_context():
        trace = AuditLog.query.filter_by(action="access.denied").first()
        assert trace is not None
        assert f"module#{ids['eps']}" in trace.target


def test_le_fondateur_garde_l_acces_a_tout(v_app):
    ids = _monde(v_app)
    client = _connexion(v_app, "Aupairworld Mada")
    for chemin in (f"/admin/modules/{ids['svt']}/modifier", f"/admin/modules/{ids['eps']}/modifier",
                   f"/admin/exercices/{ids['exo_svt']}/modifier",
                   f"/admin/exercices/{ids['exo_eps']}/modifier",
                   "/admin/exercices", "/admin/examens", "/admin/progression", "/admin/cours"):
        assert client.get(chemin).status_code == 200, chemin


# --------------------------------------------------------------------------- #
# 6. Attribution en masse par matière
# --------------------------------------------------------------------------- #
def test_le_fondateur_confie_toute_une_matiere_d_un_coup(v_app):
    _monde(v_app)
    fondateur = _connexion(v_app, "Aupairworld Mada")
    with v_app.app_context():
        svt = Subject.query.filter_by(slug="svt").first().id
        prof_svt = User.query.filter_by(username="prof.svt").first().id
        prof_eps = User.query.filter_by(username="prof.eps").first().id

    # tous les cours SVT passent au professeur EPS
    reponse = fondateur.post("/admin/cours/attribuer",
                             data={"csrf_token": _csrf(fondateur, "/admin/cours"),
                                   "subject_id": svt, "owner_id": prof_eps},
                             follow_redirects=True)
    assert reponse.status_code == 200
    assert "cours confié" in reponse.get_data(as_text=True)

    with v_app.app_context():
        for module in Module.query.filter_by(subject_id=svt).all():
            assert module.created_by == prof_eps

    page = _connexion(v_app, "prof.eps").get("/admin/modules").get_data(as_text=True)
    assert "La cellule et le vivant" in page and "Athlétisme et endurance" in page

    page_svt = _connexion(v_app, "prof.svt").get("/admin/modules").get_data(as_text=True)
    assert "La cellule et le vivant" not in page_svt


def test_un_professeur_ne_peut_pas_attribuer_des_cours(v_app):
    _monde(v_app)
    client = _connexion(v_app, "prof.svt")
    with v_app.app_context():
        eps = Subject.query.filter_by(slug="eps").first().id
        prof_eps = User.query.filter_by(username="prof.eps").first().id

    reponse = client.post("/admin/cours/attribuer",
                          data={"csrf_token": _csrf(client, "/admin/cours"),
                                "subject_id": eps, "owner_id": prof_eps})
    assert reponse.status_code == 403, "attribution réservée au fondateur"
    with v_app.app_context():
        assert AuditLog.query.filter_by(action="module.owner").count() == 0, \
            "seul le fondateur attribue les cours"


# --------------------------------------------------------------------------- #
# 7. Résultats et statistiques : ses cours seulement, élève toujours refusé
# --------------------------------------------------------------------------- #
def test_le_professeur_consulte_les_resultats_de_ses_cours(v_app):
    _monde(v_app)
    client = _connexion(v_app, "prof.svt")

    for chemin in ("/admin/notes", "/admin/statistiques"):
        reponse = client.get(chemin)
        assert reponse.status_code == 200, chemin
        assert "Vos cours" in reponse.get_data(as_text=True)

    page = client.get("/admin/notes").get_data(as_text=True)
    assert "uniquement sur les exercices et examens de vos cours" in page


def test_la_fiche_d_un_eleve_ne_montre_que_ses_cours(v_app):
    ids = _monde(v_app)
    client = _connexion(v_app, "prof.svt")
    with v_app.app_context():
        eleve = User.query.filter_by(username="apprenant").first().id

    page = client.get(f"/admin/notes/{eleve}").get_data(as_text=True)
    assert page.count("La cellule et le vivant") >= 1
    assert "Athlétisme et endurance" not in page, "le cours EPS d'un autre professeur est absent"


def test_un_eleve_n_entre_jamais_dans_les_resultats(v_app):
    _monde(v_app)
    client = _connexion(v_app, "apprenant")
    for chemin in ("/admin/notes", "/admin/statistiques", "/admin/notes/1", "/admin/progression"):
        assert client.get(chemin).status_code == 403, chemin


def test_l_export_csv_reste_reserve_au_fondateur(v_app):
    _monde(v_app)
    assert _connexion(v_app, "prof.svt").get("/admin/notes/export.csv").status_code == 403
    assert _connexion(v_app, "Aupairworld Mada").get("/admin/notes/export.csv").status_code == 200
