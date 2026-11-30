# -*- coding: utf-8 -*-
"""TIC MASTER — ACTUALITÉS 2.1 (build 1.005.8) · Aupairworld MADA.

Une régression ici se voit tout de suite sur un téléphone : un bouton qui sort
de la carte, une palette de réactions coupée, un commentaire qui prend tout
l'écran. Ces tests vérifient donc trois choses :

1. le **décor** (gabarit + feuille de style) interdit structurellement le
   débordement : palette centrée sur la barre d'actions, largeur bornée par la
   carte, boutons qui se replient, `box-sizing: border-box` partout ;
2. le **comportement** (serveur) : sept réactions, remplacement, retrait,
   commentaires et réponses, permissions ;
3. la **non-régression** : aucune fonctionnalité retirée, anciennes réactions
   toujours acceptées.
"""
from __future__ import annotations

import io
import re

import pytest

from app import create_app
from app.extensions import db
from app.models import Post, PostComment, PostReaction, REACTION_KINDS, REACTION_UI, User


# --------------------------------------------------------------------------- #
# Outils
# --------------------------------------------------------------------------- #
@pytest.fixture()
def app():
    application = create_app("testing")
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


def _utilisateur(nom: str, role: str = "user") -> User:
    u = User(username=nom, full_name=nom.capitalize(), role=role, status="active",
             study_level="Terminale", must_change_password=False)
    u.set_password("MotDePasse2026!")
    db.session.add(u)
    db.session.commit()
    return u


def _csrf(client) -> str:
    """Jeton CSRF de la session (même mécanisme que le reste de la plateforme)."""
    client.get("/auth/connexion")
    with client.session_transaction() as session:
        return session.get("csrf_token")


def _connecter(app, nom: str, role: str = "user"):
    _utilisateur(nom, role)
    client = app.test_client()
    client.post("/auth/connexion", data={
        "csrf_token": _csrf(client), "identifier": nom, "password": "MotDePasse2026!"})
    return client


def _publier(client, corps: str = "Publication de test") -> int:
    r = client.post("/actualites/publier",
                    data={"body": corps, "kind": "general"},
                    content_type="multipart/form-data",
                    headers={"X-CSRF-Token": _csrf(client)})
    assert r.status_code in (200, 201), r.get_data(as_text=True)[:300]
    return r.get_json()["id"]


def _commenter(client, post_id: int, corps: str, parent=None):
    donnees = {"body": corps}
    if parent:
        donnees["parent_id"] = str(parent)
    return client.post(f"/actualites/{post_id}/commenter", data=donnees,
                       content_type="multipart/form-data",
                       headers={"X-CSRF-Token": _csrf(client)})


# --------------------------------------------------------------------------- #
# 1. Le débordement du bouton Réagir — cause et remède
# --------------------------------------------------------------------------- #
def test_01_palette_bornee_par_la_carte(app):
    """La palette se positionne par rapport à la barre d'actions, pas au bouton.

    C'est la cause exacte du défaut signalé : ancrée sur le bouton « J'aime »
    (un tiers de la largeur), une palette de 7 emojis sortait de la carte par
    la gauche.
    """
    client = _connecter(app, "miora")
    _publier(client, "Palette de réactions")
    page = client.get("/actualites").get_data(as_text=True)
    css = client.get("/static/css/actualites.css").get_data(as_text=True)

    assert "act-react-pop" in page and "data-react-main" in page

    # La barre d'actions est le référentiel de positionnement…
    assert re.search(r"\.act-actions\s*\{[^}]*position:\s*relative", css)
    # …et le conteneur du bouton ne crée plus de contexte qui la décalerait.
    assert re.search(r"\.act-react-wrap\s*\{[^}]*position:\s*static", css)
    assert re.search(r"\.act-react-wrap\s*\{[^}]*min-width:\s*0", css)

    # Largeur bornée par la carte + repli sur plusieurs lignes.
    bloc = re.search(r"\.act-react-pop\s*\{([^}]*)\}", css).group(1)
    assert "max-width: 100%" in bloc
    assert "flex-wrap: wrap" in bloc
    assert "left: 50%" in bloc and "translateX(-50%)" in bloc

    # Zone tactile suffisante et taille fluide (pas de largeur fixe).
    bouton = re.search(r"\.act-react-pop button\s*\{([^}]*)\}", css).group(1)
    assert "clamp(" in bouton and "36px" in bouton
    assert not re.search(r"\bwidth:\s*\d{3,}px", bouton)

    # Aucune marge négative héritée dans la zone des réactions.
    assert "margin-left: -" not in css.split("act-actions")[1][:1200]


def test_02_pas_de_masquage_par_overflow(app):
    """On corrige la cause : pas de `overflow-x: hidden` ajouté sur la page."""
    client = _connecter(app, "miora")
    css = client.get("/static/css/actualites.css").get_data(as_text=True)
    ajouts = css[css.index("ACTUALITÉS 2.1"):]          # la section de ce build
    assert "overflow-x: hidden" not in ajouts
    assert "overflow-x:hidden" not in ajouts
    # `box-sizing: border-box` reste appliqué à tout le module.
    assert re.search(r"\.act \*,\s*\.act \*::before,\s*\.act \*::after\s*\{\s*box-sizing:\s*border-box", css)


def test_03_boutons_et_palette_dans_la_carte_au_rendu(app):
    """Contrôle de structure : chaque bouton de la barre est un enfant direct.

    Une palette posée en frère immédiat du bouton, dans un conteneur plus
    étroit, est exactement ce qui débordait : on vérifie l'imbrication réelle
    produite par le gabarit.
    """
    client = _connecter(app, "miora")
    _publier(client, "Réactions à tester")
    page = client.get("/actualites").get_data(as_text=True)
    bloc = page[page.index('class="act-actions"'):]
    bloc = bloc[:bloc.index("</section>")]
    # Ordre attendu : conteneur du bouton Réagir, puis les deux autres actions.
    assert bloc.index("act-react-wrap") < bloc.index('data-comment-focus')
    assert bloc.index("act-react-pop") < bloc.index('data-comment-focus')
    # La palette n'est jamais rendue hors du conteneur des actions.
    assert page.index('class="act-actions"') < page.index('class="act-react-pop"')


# --------------------------------------------------------------------------- #
# 2. Les sept réactions demandées
# --------------------------------------------------------------------------- #
def test_04_sept_reactions_affichees_dans_l_ordre(app):
    client = _connecter(app, "miora")
    _publier(client, "Sept réactions")
    page = client.get("/actualites").get_data(as_text=True)
    attendus = ["👍", "❤️", "😂", "😢", "😮", "👏", "😡"]
    bloc = page[page.index('class="act-react-pop"'):]
    bloc = bloc[:bloc.index("</div>")]
    positions = [bloc.index(e) for e in attendus]
    assert positions == sorted(positions), "ordre : J'aime, J'adore, Haha, Triste, Waouh, Bravo, Colère"
    assert REACTION_UI == ("like", "love", "haha", "sad", "wow", "bravo", "angry")


def test_05_reagir_changer_retirer(app):
    client = _connecter(app, "miora")
    pid = _publier(client, "Cycle de réaction")
    entetes = {"X-CSRF-Token": _csrf(client)}

    r = client.post(f"/actualites/{pid}/reagir", json={"kind": "angry"}, headers=entetes)
    assert r.status_code == 200 and r.get_json()["current"] == "angry"
    assert r.get_json()["total"] == 1

    r = client.post(f"/actualites/{pid}/reagir", json={"kind": "love"}, headers=entetes)
    assert r.get_json()["current"] == "love", "une seule réaction par personne : elle est remplacée"
    assert r.get_json()["total"] == 1

    r = client.post(f"/actualites/{pid}/reagir", json={"kind": "love"}, headers=entetes)
    assert r.get_json()["current"] == "" and r.get_json()["total"] == 0, "recliquer retire"

    with app.app_context():
        assert PostReaction.query.filter_by(post_id=pid).count() == 0


def test_06_anciennes_reactions_conservees(app):
    """`fist` et `party` ont existé : elles restent lisibles et utilisables."""
    client = _connecter(app, "miora")
    pid = _publier(client, "Anciennes réactions")
    entetes = {"X-CSRF-Token": _csrf(client)}
    for ancien in ("fist", "party"):
        r = client.post(f"/actualites/{pid}/reagir", json={"kind": ancien}, headers=entetes)
        assert r.get_json()["current"] == ancien
        assert ancien in REACTION_KINDS
    page = client.get("/actualites").get_data(as_text=True)
    assert "🤜" in page or "🎉" in page, "les anciennes réactions s'affichent encore"


def test_07_reaction_inconnue_refusee(app):
    client = _connecter(app, "miora")
    pid = _publier(client, "Réaction invalide")
    r = client.post(f"/actualites/{pid}/reagir", json={"kind": "<script>"},
                    headers={"X-CSRF-Token": _csrf(client)})
    assert r.status_code == 400


# --------------------------------------------------------------------------- #
# 3. Commentaires compacts, réponses repliables
# --------------------------------------------------------------------------- #
def test_08_deux_commentaires_et_deux_reponses_visibles(app):
    client = _connecter(app, "miora")
    pid = _publier(client, "Beaucoup de monde")
    for i in range(6):
        _commenter(client, pid, f"Commentaire {i}")
    page = client.get("/actualites").get_data(as_text=True)
    bloc = page[page.index(f'data-comments="{pid}"'):]
    bloc = bloc[:bloc.index('class="act-comment-form"')]
    # Deux racines rendues ; les quatre autres restent derrière le bouton.
    assert bloc.count('<article class="act-cmt"') == 2, "deux commentaires visibles seulement"
    assert "4 autres commentaires" in bloc, "le reste est derrière un bouton"


def test_09_reponses_repliables(app):
    client = _connecter(app, "miora")
    pid = _publier(client, "Réponses")
    racine = _commenter(client, pid, "Question").get_json()["comment"]["id"]
    for i in range(5):
        _commenter(client, pid, f"Réponse {i}", parent=racine)

    page = client.get("/actualites").get_data(as_text=True)
    bloc = page[page.index(f'data-comment="{racine}"'):]
    bloc = bloc[:bloc.index("act-thread-more")]
    assert bloc.count("act-cmt--reply") == 2, "deux réponses visibles"
    assert "réponse" in page.lower()

    # L'API sert le reste, par lots
    r = client.get(f"/actualites/commentaire/{racine}/reponses?offset=2&limite=10")
    assert r.status_code == 200
    assert r.get_json()["restants"] == 0
    assert r.get_json()["html"].count("act-cmt--reply") == 3


def test_10_bouton_reduire_present_dans_le_script(app):
    client = _connecter(app, "miora")
    js = client.get("/static/js/actualites.js").get_data(as_text=True)
    assert "data-replies-collapse" in js
    assert "Réduire les réponses" in js
    assert "Masquer les réponses" in js, "le libellé du serveur reste utilisé quand tout est chargé"


# --------------------------------------------------------------------------- #
# 4. Zone de saisie
# --------------------------------------------------------------------------- #
def test_11_zone_de_saisie_moderne(app):
    client = _connecter(app, "miora")
    _publier(client, "Écrire un commentaire")
    page = client.get("/actualites").get_data(as_text=True)
    assert 'class="act-comment-field"' in page
    assert "<textarea" in page and "data-comment-input" in page, "champ auto-extensible"
    assert 'class="act-send"' in page and "data-comment-send" in page
    assert 'enterkeyhint="send"' in page, "clavier Android : touche d'envoi"
    css = client.get("/static/css/actualites.css").get_data(as_text=True)
    assert "max-height: 132px" in css and "resize: none" in css
    assert '[aria-busy="true"]' in css, "indicateur de chargement stylé"


def test_12_commentaire_publie_sans_recharger(app):
    """La réponse de l'API contient le HTML du nouveau commentaire."""
    client = _connecter(app, "miora")
    pid = _publier(client, "Insertion directe")
    r = _commenter(client, pid, "Bonjour la classe")
    assert r.status_code in (200, 201)
    donnees = r.get_json()
    assert donnees["total"] == 1
    assert "Bonjour la classe" in donnees["html"]
    assert 'class="act-cmt"' in donnees["html"]


def test_13_double_clic_ne_cree_pas_de_doublon(app):
    """Le double envoi est empêché par un verrou dans le navigateur.

    Honnêteté : le serveur, lui, accepte deux commentaires de texte identique
    (comme un vrai réseau social : répéter « merci » deux fois est légitime).
    On vérifie donc (a) le verrou côté client, (b) le bouton mis en attente,
    (c) que deux envois réels produisent bien deux commentaires distincts.
    """
    client = _connecter(app, "miora")
    pid = _publier(client, "Anti-doublon")
    js = client.get("/static/js/actualites.js").get_data(as_text=True)
    assert 'var cle = "cmt:" + idPost + ":" + (parentId || 0);' in js
    assert "if (!verrou(cle)) return false;" in js, "un seul envoi à la fois par fil"
    assert 'bouton.setAttribute("aria-busy", "true")' in js
    assert "bouton.disabled = true" in js

    entetes = {"X-CSRF-Token": _csrf(client)}
    for _ in range(2):
        client.post(f"/actualites/{pid}/commenter", data={"body": "Deux fois"},
                    content_type="multipart/form-data", headers=entetes)
    with app.app_context():
        assert PostComment.query.filter_by(post_id=pid).count() == 2


# --------------------------------------------------------------------------- #
# 5. Permissions et sécurité
# --------------------------------------------------------------------------- #
def test_14_on_ne_modifie_pas_le_commentaire_d_autrui(app):
    auteur = _connecter(app, "miora")
    pid = _publier(auteur, "Permissions")
    cid = _commenter(auteur, pid, "Mon commentaire").get_json()["comment"]["id"]

    autre = _connecter(app, "koto")
    jeton = _csrf(autre)
    r = autre.post(f"/actualites/commentaire/{cid}/modifier", json={"body": "piraté"},
                   headers={"X-CSRF-Token": jeton})
    assert r.status_code == 403
    r = autre.post(f"/actualites/commentaire/{cid}/supprimer", json={},
                   headers={"X-CSRF-Token": jeton})
    assert r.status_code == 403

    with app.app_context():
        assert db.session.get(PostComment, cid).body == "Mon commentaire"


def test_15_html_neutre_a_l_enregistrement_et_a_l_affichage(app):
    """Deux barrières : `clean_text()` retire les balises, Jinja échappe le reste."""
    client = _connecter(app, "miora")
    pid = _publier(client, "Sécurité")
    r = _commenter(client, pid, "<script>alert('x')</script> coucou <b>gras</b>")
    assert r.status_code in (200, 201)
    assert "<script" not in r.get_json()["comment"]["body"], "les balises sont retirées à l'enregistrement"

    page = client.get("/actualites").get_data(as_text=True)
    assert "<script>alert" not in page, "aucune balise exécutable dans la page"
    assert "coucou" in page, "le texte légitime est conservé"

    # Une publication contenant du HTML est également neutralisée.
    autre = _publier(client, "<img src=x onerror=alert(1)> texte")
    page = client.get("/actualites").get_data(as_text=True)
    assert "onerror" not in page


def test_16_commentaire_et_reponse_visibles_apres_publication(app):
    client = _connecter(app, "miora")
    pid = _publier(client, "Fil complet")
    r = _commenter(client, pid, "Premier")
    cid = r.get_json()["comment"]["id"]
    r2 = _commenter(client, pid, "Une réponse", parent=cid)
    assert r2.status_code in (200, 201)
    assert r2.get_json()["total"] == 2, "le compteur du fil inclut les réponses"


# --------------------------------------------------------------------------- #
# 6. Rien n'a été retiré
# --------------------------------------------------------------------------- #
def test_17_fonctionnalites_conservees(app):
    client = _connecter(app, "miora")
    _publier(client, "Tout doit rester")
    page = client.get("/actualites").get_data(as_text=True)
    for morceau in ("data-share", "data-report", "data-post-menu", "act-stories",
                    "act-composer", "act-filters", "data-more-comments",
                    "act-media", "act-counters"):
        assert morceau in page or morceau in client.get("/static/css/actualites.css").get_data(as_text=True) \
            or morceau in client.get("/static/js/actualites.js").get_data(as_text=True), morceau


def test_18_pages_inchangees(app):
    client = _connecter(app, "miora")
    for chemin in ("/actualites", "/actualites?filtre=recent", "/actualites?filtre=populaires"):
        assert client.get(chemin).status_code == 200, chemin


def test_19_jeton_csrf_obligatoire(app):
    client = _connecter(app, "miora")
    pid = _publier(client, "CSRF")
    r = client.post(f"/actualites/{pid}/commenter", json={"body": "sans jeton"})
    assert r.status_code in (400, 403)
    with app.app_context():
        assert PostComment.query.filter_by(post_id=pid).count() == 0


def test_20_compteur_vide_discret(app):
    """Un fil avec des commentaires mais aucune réaction n'affiche pas « 0 »."""
    client = _connecter(app, "miora")
    pid = _publier(client, "Sans réaction")
    _commenter(client, pid, "Un commentaire suffit à afficher la ligne")
    page = client.get("/actualites").get_data(as_text=True)
    assert 'class="act-count-empty"' in page
    # Dans la carte de cette publication, aucun « 0 » n'est affiché pour les réactions.
    debut = page.index(f'id="post-{pid}"')
    bloc = page[debut:page.index('class="act-actions"', debut)]
    assert "<b>0</b>" not in bloc
