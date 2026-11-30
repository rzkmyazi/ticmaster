# -*- coding: utf-8 -*-
"""Build 1.038.0 — « ALLER EN ALLEMAGNE 🇩🇪 ».

Demande du fondateur (16/11/2026) : un espace premium pour préparer un départ
en Allemagne et apprendre l'allemand, **sans rien casser** :

> « Ne rien modifier, ne rien supprimer d'existant… Tous les boutons doivent
>   être réellement fonctionnels… La progression doit être sauvegardée et
>   conservée après déconnexion… Aucune fausse IA, aucune donnée fictive. »

Ces tests protègent les quatre promesses qui se vérifient :
1. le module **s'ajoute** (carte, menu, routes) sans toucher aux autres espaces ;
2. le **déverrouillage est calculé par le serveur** — pas par la page ;
3. la **progression survit à la déconnexion** (tables dédiées, contraintes
   d'unicité par personne) et les favoris restent privés ;
4. **aucun bouton décoratif** : tout élément cliquable mène quelque part ou
   appelle une API qui répond.
"""

from __future__ import annotations

import re
import tempfile
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parents[1]
CONTENU = RACINE / "app" / "deutsch.py"
VUE = RACINE / "app" / "blueprints" / "allemagne.py"
CSS = RACINE / "app" / "static" / "css" / "deutsch.css"
JS = RACINE / "app" / "static" / "js" / "deutsch.js"
TABLEAU_DE_BORD = RACINE / "app" / "templates" / "user" / "dashboard.html"
BASE = RACINE / "app" / "templates" / "base.html"


# ---------------------------------------------------------------------------
# Terrain : deux élèves et un professeur, base SQLite neuve à chaque test.
# ---------------------------------------------------------------------------
@pytest.fixture()
def app():
    from app import create_app
    from app.extensions import db
    from app.models import User

    dossier = tempfile.mkdtemp(prefix="tm1038_")
    application = create_app("testing")
    application.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{dossier}/test.db"
    application.config["UPLOAD_FOLDER"] = f"{dossier}/uploads"
    with application.app_context():
        db.drop_all()
        db.create_all()
        for identifiant, nom, role in (("alice", "Alice Andria", "user"),
                                       ("bob", "Bob Razafy", "user"),
                                       ("prof", "M. Rakoto", "admin")):
            compte = User(username=identifiant, full_name=nom, email=f"{identifiant}@t.local",
                          role=role, status="active", must_change_password=False,
                          study_level="6eme")
            compte.set_password("MotDePasse2026!")
            db.session.add(compte)
        db.session.commit()
        from app.security import core as _core
        try:
            _core.limiter._events.clear()
        except Exception:                      # pragma: no cover - confort
            pass
    yield application


def _connecte(app, identifiant):
    client = app.test_client()
    page = client.get("/auth/connexion").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": identifiant,
                                         "password": "MotDePasse2026!"})
    return client


def _jeton(client):
    page = client.get("/allemagne/deutsch").get_data(as_text=True)
    return re.search(r'name="csrf-token" content="([^"]+)"', page).group(1)


def _post(client, url, charge):
    jeton = _jeton(client)
    return client.post(url, json=dict(charge, csrf_token=jeton),
                       headers={"X-CSRF-Token": jeton})


def _plat(html):
    """Texte lisible : espaces insécables et retours à la ligne normalisés."""
    return re.sub(r"\s+", " ", html.replace("&nbsp;", " ").replace("\xa0", " "))


def _terminer(client, cle, score=100, mots=None):
    return _post(client, f"/allemagne/api/lecon/{cle}/terminer",
                 {"score": score, "mots": mots or []})


# ---------------------------------------------------------------------------
# 1. Le module s'ajoute, il ne remplace rien
# ---------------------------------------------------------------------------
def test_carte_sur_mon_espace_avec_le_texte_demande(app):
    client = _connecte(app, "alice")
    page = client.get("/espace").get_data(as_text=True)
    assert 'class="de-carte"' in page, "la carte d'accès doit être sur Mon espace"
    assert 'href="/allemagne/"' in page
    assert ("Prépare ton avenir en Allemagne : découvre les opportunités, apprends"
            in re.sub(r"\s+", " ", page))
    assert "css/deutsch.css" in page, "la feuille du module doit être chargée"


def test_carte_absente_pour_le_personnel_sans_casser_sa_redirection(app):
    client = _connecte(app, "prof")
    reponse = client.get("/espace")
    assert reponse.status_code == 302 and "/admin" in reponse.headers["Location"]


def test_page_accueil_mots_exacts(app):
    client = _connecte(app, "alice")
    page = client.get("/allemagne/").get_data(as_text=True)
    plat = _plat(page)
    assert "Dein Weg nach" in plat and "Deutschland" in plat
    assert ("Ton aventure en Allemagne commence ici ! Apprends la langue, découvre le "
            "programme Au Pair et prépare ton départ étape par étape." in plat)
    assert "Devenir Au Pair en Allemagne" in plat
    for puce in ("Découvrir le programme Au Pair", "Connaître les conditions",
                 "Comprendre les missions", "avantages et les responsabilités",
                 "Préparer ton entretien", "te présenter en allemand"):
        assert puce in plat, f"puce attendue absente : {puce}"
    # le bouton « Commencer » mène au tableau de bord d'apprentissage
    assert 'href="/allemagne/deutsch"' in page


def test_tableau_de_bord_allemand_titre_et_indicateurs(app):
    client = _connecte(app, "alice")
    page = client.get("/allemagne/deutsch").get_data(as_text=True)
    plat = _plat(page)
    assert "Willkommen beim" in plat and "Deutschlernen!" in plat
    assert "Bienvenue dans ton espace d'apprentissage de l'allemand." in plat
    for indicateur in ("Niveau actuel", "Progression", "Leçons terminées",
                       "Mots appris", "Série"):
        assert indicateur in plat
    assert "Progression globale du parcours" in plat


def test_navigation_huit_entrees_et_retour(app):
    client = _connecte(app, "alice")
    page = client.get("/allemagne/deutsch").get_data(as_text=True)
    for libelle in ("Accueil", "Mes cours", "Parcours Au Pair", "Vocabulaire",
                    "Écoute", "Exercices", "Ma progression", "Paramètres"):
        assert libelle in page, f"entrée de navigation manquante : {libelle}"
    assert 'href="/espace"' in page, "le bouton Retour vers Mon espace doit exister"


def test_menu_general_garde_toutes_les_entrees_existantes(app):
    source = BASE.read_text(encoding="utf-8")
    # entrées historiques toujours présentes…
    for route in ("user.dashboard", "learning.catalog", "devoirs.index",
                  "bibliotheque.index", "social.messages", "actualites.index"):
        assert f"url_for('{route}')" in source
    # …et la nouvelle, ajoutée à la fin de « Mon espace »
    assert "allemagne.accueil" in source


def test_aucune_route_existante_modifiee(app):
    """Les préfixes historiques répondent toujours (aucune collision)."""
    client = _connecte(app, "alice")
    for chemin in ("/espace", "/cours", "/messages", "/bibliotheque",
                   "/emploi-du-temps", "/devoirs", "/examens"):
        assert client.get(chemin).status_code < 500, chemin


# ---------------------------------------------------------------------------
# 2. Déverrouillage calculé par le serveur
# ---------------------------------------------------------------------------
def test_premiere_lecon_ouverte_et_suivantes_verrouillees(app):
    client = _connecte(app, "alice")
    assert client.get("/allemagne/lecon/a1-01").status_code == 200
    assert client.get("/allemagne/lecon/a1-02").status_code == 403
    assert "verrouillée" in client.get("/allemagne/lecon/a1-02").get_data(as_text=True)


def test_niveaux_superieurs_fermes_au_depart(app):
    client = _connecte(app, "alice")
    for cle in ("a2-01", "b1-01", "aup-01"):
        assert client.get(f"/allemagne/lecon/{cle}").status_code == 403, cle


def test_api_refuse_une_lecon_verrouillee(app):
    client = _connecte(app, "alice")
    reponse = _terminer(client, "a1-05", 100)
    assert reponse.status_code == 403
    assert reponse.get_json()["ok"] is False


def test_moitie_du_a1_ouvre_le_parcours_au_pair_et_le_a2(app):
    client = _connecte(app, "alice")
    # 10 leçons terminées : c'est le socle historique de l'A1 (moitié des
    # 20 leçons d'avant le programme officiel), qui ouvre toujours l'A2.
    a1 = [f"a1-{i:02d}" for i in range(1, 11)]
    for cle in a1:
        assert _terminer(client, cle).status_code == 200, cle
    assert client.get("/allemagne/lecon/aup-01").status_code == 200
    assert client.get("/allemagne/lecon/a2-01").status_code == 200
    # B1 reste fermé : A2 n'est qu'à 0 %
    assert client.get("/allemagne/lecon/b1-01").status_code == 403


def test_lecon_inconnue_renvoie_vers_le_tableau_de_bord(app):
    client = _connecte(app, "alice")
    reponse = client.get("/allemagne/lecon/zz-99")
    assert reponse.status_code == 302 and "/allemagne/deutsch" in reponse.headers["Location"]


# ---------------------------------------------------------------------------
# 3. Progression sauvegardée, conservée, privée
# ---------------------------------------------------------------------------
def test_progression_conservee_apres_deconnexion(app):
    client = _connecte(app, "alice")
    assert _terminer(client, "a1-01", 90, ["das Wasser"]).status_code == 200
    client.get("/auth/deconnexion")
    client = _connecte(app, "alice")
    page = client.get("/allemagne/progression").get_data(as_text=True)
    plat = _plat(page)
    from app import deutsch as cours
    assert f"Leçons terminées : <strong>1/{cours.total_lecons()}" in plat
    assert "a1-02" in client.get("/allemagne/cours").get_data(as_text=True)


def test_meilleur_score_conserve_et_xp_non_inflates(app):
    client = _connecte(app, "alice")
    premier = _terminer(client, "a1-01", 90).get_json()
    second = _terminer(client, "a1-01", 40).get_json()
    assert premier["score"] == 90
    assert second["score"] == 90, "un score plus bas ne doit pas écraser le meilleur"
    assert second["gagne"] == 0, "rejouer une leçon ne doit pas rapporter d'XP"


def test_xp_et_serie_calcules(app):
    client = _connecte(app, "alice")
    d = _terminer(client, "a1-01", 100).get_json()
    assert d["xp"] >= 20 and d["serie"] == 1
    from app.models import DeutschProfil
    with app.app_context():
        fiche = DeutschProfil.query.filter_by(user_id=1).first()
        assert fiche is not None and fiche.xp == d["xp"]
        assert fiche.dernier_jour, "le jour d'apprentissage doit être daté (UTC)"


def test_progression_privee_entre_eleves(app):
    alice = _connecte(app, "alice")
    _terminer(alice, "a1-01", 100, ["der Tag"])
    bob = _connecte(app, "bob")
    page = _plat(bob.get("/allemagne/progression").get_data(as_text=True))
    from app import deutsch as cours
    assert f"Leçons terminées : <strong>0/{cours.total_lecons()}" in page
    assert "Mots appris : <strong>0" in page
    assert bob.get("/allemagne/lecon/a1-02").status_code == 403


def test_favoris_prives_et_bascule(app):
    alice = _connecte(app, "alice")
    ajout = _post(alice, "/allemagne/api/favori", {"phrase": "p01"}).get_json()
    assert ajout == {"ok": True, "favori": True, "total": 1}
    bob = _connecte(app, "bob")
    page = bob.get("/allemagne/phrases").get_data(as_text=True)
    assert 'data-de-favori="p01"' in page and 'aria-pressed="true"' not in page.split("p01")[0][-40:]
    assert "0 en favori" in page
    retrait = _post(alice, "/allemagne/api/favori", {"phrase": "p01"}).get_json()
    assert retrait["favori"] is False and retrait["total"] == 0


def test_favori_inconnu_refuse(app):
    client = _connecte(app, "alice")
    assert _post(client, "/allemagne/api/favori", {"phrase": "nope"}).status_code == 404


def test_mots_appris_enregistres_sans_doublon(app):
    client = _connecte(app, "alice")
    premier = _post(client, "/allemagne/api/mot", {"mot": "das Haus", "reussi": True}).get_json()
    second = _post(client, "/allemagne/api/mot", {"mot": "das Haus", "reussi": True}).get_json()
    assert premier["mots"] == 1 and second["mots"] == 1, "un mot ne doit pas être compté deux fois"
    assert second["xp"] == premier["xp"] + 2


# ---------------------------------------------------------------------------
# 4. Correction côté serveur
# ---------------------------------------------------------------------------
def test_correction_qcm_par_le_serveur(app):
    client = _connecte(app, "alice")
    juste = _post(client, "/allemagne/api/exercice", {"id": "a1-01:0", "reponse": 1}).get_json()
    faux = _post(client, "/allemagne/api/exercice", {"id": "a1-01:0", "reponse": 0}).get_json()
    assert juste["juste"] is True and juste["attendu"]
    assert faux["juste"] is False and faux["attendu"]


def test_correction_texte_tolere_casse_accents_espaces(app):
    client = _connecte(app, "alice")
    for saisie in ("Wie", "wie", "  wie  ", "WIE"):
        d = _post(client, "/allemagne/api/exercice", {"id": "a1-01:2", "reponse": saisie}).get_json()
        assert d["juste"] is True, saisie
    refus = _post(client, "/allemagne/api/exercice", {"id": "a1-01:2", "reponse": "Wo"}).get_json()
    assert refus["juste"] is False


def test_exercice_inconnu_renvoie_404(app):
    client = _connecte(app, "alice")
    for identifiant in ("zz:0", "a1-01", "a1-01:99"):
        assert _post(client, "/allemagne/api/exercice", {"id": identifiant, "reponse": 1}).status_code == 404


def test_api_protegee_sans_connexion(app):
    client = app.test_client()
    assert client.get("/allemagne/").status_code == 302
    assert client.post("/allemagne/api/favori", json={"phrase": "p01"}).status_code in (302, 401, 400)
    # et sans jeton CSRF, la requête est refusée
    client = _connecte(app, "alice")
    assert client.post("/allemagne/api/favori", json={"phrase": "p01"}).status_code == 400


# ---------------------------------------------------------------------------
# 5. Aucun bouton décoratif, aucun lien mort
# ---------------------------------------------------------------------------
HOOKS_JS = {
    "data-dit", "data-de-verifier", "data-de-verifier-libre", "data-de-terminer",
    "data-de-favori", "data-de-reponse", "data-de-melanger", "data-de-ecouter",
    "data-de-voir-fr", "data-de-voir-transcript", "data-de-dialogue", "data-de-oral", "data-de-apercu-voix",
    # build 1.041.5 — l'assistante virtuelle (assistante.js)
    "data-assistante-bouton", "data-assistante-fermer", "data-assistante-suggestion",
}


def _boutons(html):
    return re.findall(r"<button\b[^>]*>", html)


def test_chaque_bouton_est_branche(app):
    """Un bouton sans formulaire doit porter un attribut réellement écouté par le JS."""
    client = _connecte(app, "alice")
    for chemin in ("/allemagne/", "/allemagne/deutsch", "/allemagne/lecon/a1-01",
                   "/allemagne/vocabulaire", "/allemagne/phrases", "/allemagne/ecoute",
                   "/allemagne/exercices", "/allemagne/parametres"):
        html = client.get(chemin).get_data(as_text=True)
        # on ne juge que ce que le module ajoute : la coquille du site a ses
        # propres boutons (menu, thème, notifications) déjà testés ailleurs
        debut = html.find('class="de-shell"')
        fin = html.find('<footer class="foot"')
        page = html[debut:fin] if debut != -1 and fin > debut else html
        for bouton in _boutons(page):
            branche = any(hook in bouton for hook in HOOKS_JS)
            soumission = 'type="submit"' in bouton
            if soumission:
                continue
            assert branche, f"bouton non branché dans {chemin} : {bouton[:110]}"


def test_javascript_ecoute_chaque_hook(app):
    """Chaque hook doit être réellement écouté par l'un des scripts du module."""
    source = JS.read_text(encoding="utf-8")
    assistante = JS.with_name("assistante.js")
    if assistante.exists():
        source += assistante.read_text(encoding="utf-8")
    for hook in HOOKS_JS:
        assert hook in source, f"le JS ne gère pas {hook}"


def test_aucun_lien_mort_dans_le_module(app):
    client = _connecte(app, "alice")
    vus = set()
    for depart in ("/allemagne/", "/allemagne/deutsch", "/allemagne/cours",
                   "/allemagne/lecon/a1-01", "/allemagne/exercices", "/allemagne/parametres",
                   "/espace"):
        html = client.get(depart).get_data(as_text=True)
        for href in re.findall(r'href="(/allemagne[^"#?]*)"', html):
            if href in vus:
                continue
            vus.add(href)
            code = client.get(href).status_code
            if "/lecon/" in href:
                # une leçon verrouillée doit répondre 403 (jamais 404 ni 500)
                assert code in (200, 403), f"{href} → {code}"
            else:
                assert code < 400, f"lien mort : {href} → {code}"
    assert len(vus) >= 8


def test_pas_de_debordement_horizontal_dans_le_css(app):
    source = CSS.read_text(encoding="utf-8")
    assert "overflow-x: hidden" not in source, "le débordement se corrige à la cause"
    assert "100vw" not in source
    assert "min-width: 0" in source and "minmax(min(100%" in source


def test_module_respecte_les_trois_peaux(app):
    source = CSS.read_text(encoding="utf-8")
    # les jetons du design system sont consommés, pas redéfinis en dur
    for jeton in ("var(--surface)", "var(--line)", "var(--text)", "var(--radius-lg)"):
        assert jeton in source
    assert '[data-theme]' in source, "la priorité de couleur de la peau crème est gérée"


# ---------------------------------------------------------------------------
# 6. Contenu : cohérence et volume
# ---------------------------------------------------------------------------
def test_contenu_des_niveaux_et_des_modules(app):
    from app import deutsch as cours
    # Build 1.041.2 : le programme officiel A1 (A1.1 + A1.2 Berlin)
    # ajoute 31 leçons aux 20 historiques.
    attendus = {"A1": 51, "A2": 7, "B1": 5, "AUP": 9, "B2": 6}
    for cle, nombre in attendus.items():
        assert len(cours.lecons_du_niveau(cle)) == nombre, cle
    assert cours.total_lecons() == sum(attendus.values())
    # chaque leçon est complète : objectif, explication, vocabulaire, exercices
    for lecon in cours.lecons_ordonnees():
        assert lecon["objectif"].strip()
        assert len(lecon["explication"]) > 40
        assert lecon["vocabulaire"], lecon["cle"]
        assert lecon["exercices"], lecon["cle"]
        for mot in lecon["vocabulaire"]:
            assert len(mot) == 3, f"prononciation manquante : {lecon['cle']}"


def test_bibliotheque_de_phrases_couvre_les_themes_du_projet(app):
    from app import deutsch as cours
    assert len(cours.PHRASES) >= 7
    themes = {p["theme"] for p in cours.PHRASES}
    for theme in ("Se présenter", "Projet Au Pair", "Qualités", "Motivation",
                  "Expérience", "Entretien"):
        assert theme in themes, theme
    for phrase in cours.PHRASES:
        assert phrase["de"] and phrase["fr"] and phrase["pron"]
        assert cours.phrase(phrase["cle"]) is phrase


# ---------------------------------------------------------------------------
# 7. Contenu A1 enrichi (build 1.038.1)
# ---------------------------------------------------------------------------
def test_a1_double_de_lecons_et_cinq_exercices_chacun(app):
    from app import deutsch as cours
    a1 = cours.lecons_du_niveau("A1")
    # Build 1.041.2 : 20 leçons historiques + 31 leçons du programme officiel.
    assert len(a1) == 51
    assert [l["ordre"] for l in a1] == list(range(1, 52)), "l'ordre doit rester continu"
    # Les vingt leçons d'origine gardent leur format : cinq exercices chacune.
    for lecon in a1[:20]:
        assert len(lecon["exercices"]) == 5, lecon["cle"]
    for lecon in a1:
        assert lecon["vocabulaire"] and lecon["phrases"], lecon["cle"]


def test_a1_aucune_question_en_double(app):
    from app import deutsch as cours
    vues = {}
    for lecon in cours.lecons_du_niveau("A1"):
        for ex in lecon["exercices"]:
            cle = ex["question"].strip().lower()
            assert cle not in vues, f"question en double : {ex['question']} ({lecon['cle']} / {vues.get(cle)})"
            vues[cle] = lecon["cle"]


def test_a1_chaque_bonne_reponse_est_acceptee_par_le_serveur(app):
    """Le corrigé d'un exercice doit être reconnu juste par `verifier_exercice`."""
    from app import deutsch as cours
    for lecon in cours.lecons_du_niveau("A1"):
        for ex in lecon["exercices"]:
            assert ex.get("explication"), f"explication manquante : {ex['question']}"
            if ex["type"] == "qcm":
                assert 0 <= ex["bonne"] < len(ex["choix"]), lecon["cle"]
                assert cours.verifier_exercice(ex, ex["bonne"]), lecon["cle"]
            else:
                assert ex.get("reponses")
                for reponse in ex["reponses"]:
                    assert cours.verifier_exercice(ex, reponse), (lecon["cle"], reponse)


def test_nouvelles_lecons_a1_accessibles_dans_l_ordre(app):
    """a1-11 ne s'ouvre qu'après a1-10, et l'API de correction la sert."""
    client = _connecte(app, "alice")
    assert client.get("/allemagne/lecon/a1-11").status_code == 403
    for i in range(1, 11):
        assert _terminer(client, f"a1-{i:02d}").status_code == 200
    assert client.get("/allemagne/lecon/a1-11").status_code == 200
    page = client.get("/allemagne/lecon/a1-11").get_data(as_text=True)
    assert "Les articles et le genre" in page
    assert "data-de-exercice=\"a1-11:0\"" in page and "data-de-exercice=\"a1-11:4\"" in page

    # correction serveur sur une question de la nouvelle série
    juste = _post(client, "/allemagne/api/exercice", {"id": "a1-11:0", "reponse": 1}).get_json()
    faux = _post(client, "/allemagne/api/exercice", {"id": "a1-11:0", "reponse": 0}).get_json()
    assert juste["juste"] is True and faux["juste"] is False
    assert juste["attendu"]


def test_banque_exercices_compte_les_nouveaux(app):
    from app import deutsch as cours
    total = sum(len(lecon["exercices"]) for lecon in cours.lecons_ordonnees())
    assert total >= 163, "les 163 exercices de la 1.038.1 ne doivent pas disparaître"
    client = _connecte(app, "alice")
    page = client.get("/allemagne/exercices").get_data(as_text=True)
    plat = _plat(page)
    assert f"Exercices : <strong>{total}</strong>" in plat
    assert page.count("data-de-exercice") >= total


def test_les_tables_sont_neuves_et_isolees(app):
    from sqlalchemy import inspect
    from app.extensions import db
    with app.app_context():
        tables = set(inspect(db.engine).get_table_names())
    for table in ("deutsch_profils", "deutsch_lecons", "deutsch_mots", "deutsch_favoris"):
        assert table in tables
    # aucune table historique n'a disparu
    for table in ("users", "messages", "subjects", "modules", "lessons"):
        assert table in tables, table


def test_consulter_mon_espace_ne_cree_pas_de_profil(app):
    """Lire la carte ne doit pas écrire en base (aucun effet de bord)."""
    from app.models import DeutschProfil
    client = _connecte(app, "alice")
    client.get("/espace")
    with app.app_context():
        assert DeutschProfil.query.count() == 0
