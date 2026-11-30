# -*- coding: utf-8 -*-
"""V3.5 — Navigation par sous-catégories : icônes cohérentes et comptages.

Le fondateur a demandé des « sous-catégories intelligentes, avec des menus
déroulants et des icônes cohérentes ». Trois besoins concrets :

1. **Des icônes cohérentes.** Les matières et les catégories stockent leur
   icône en base : parfois un emoji (`💻`, `🗺️`), parfois une image envoyée,
   parfois un nom d'icône SVG. Résultat : à côté de nos icônes trait fin, des
   emojis de styles très différents (Apple, Android, Windows). Ce module donne
   une icône SVG **au trait** aux catégories livrées avec la plateforme, tout
   en respectant l'emoji ou l'image choisis par le fondateur pour une
   catégorie qu'il crée lui-même.

2. **Des sous-catégories intelligentes.** Une catégorie n'est proposée que si
   elle contient réellement un cours visible ; le nombre de cours est affiché ;
   les cours sans catégorie sont regroupés à part (« Autres cours »).

3. **Des menus déroulants.** Les groupes de navigation et les catégories sont
   repliables, avec une icône unique par groupe (la même partout : menu,
   catalogue, palette Ctrl+K).

Aucune donnée n'est modifiée : ce module **lit** les catégories et propose un
rendu. Les emojis restent en base.
"""
from __future__ import annotations

from markupsafe import Markup, escape

# --------------------------------------------------------------------------- #
# 1. Icônes des catégories livrées avec la plateforme
# --------------------------------------------------------------------------- #
#: slug de catégorie → icône du jeu SVG (`app/templates/_sprite.html`).
ICONES_CATEGORIES: dict[str, str] = {
    # TIC
    "introduction-aux-tic": "cpu",
    "bureautique": "file",
    "internet-et-securite": "shield",
    "algorithmique-et-code": "code",
    "tic-reseaux-et-materiel": "wifi",
    # Histoire-Géographie
    "histoire-geographie-histoire": "history",
    "histoire-geographie-geographie": "map",
    "histoire-geographie-cartographie": "pin",
    "histoire-geographie-patrimoine-et-cultures": "star",
    # EPS
    "eps-athletisme": "activity",
    "eps-sports-collectifs": "trophy",
    "eps-gymnastique-et-souplesse": "sparkles",
    "eps-sante-et-bien-etre": "target",
    # Anglais
    "anglais-grammaire": "edit",
    "anglais-vocabulaire": "book-open",
    "anglais-comprehension-ecrite": "book",
    "anglais-conversation": "message",
    # Philosophie
    "philosophie-ethique-et-morale": "shield-alert",
    "philosophie-logique-et-argumentation": "grid",
    "philosophie-auteurs-et-textes": "books",
    # SVT
    "svt-biologie-humaine": "activity",
    "svt-ecologie-et-environnement": "globe",
    "svt-geologie": "layers",
    # Physique-Chimie
    "physique-chimie-mecanique": "settings",
    "physique-chimie-electricite": "zap",
    "physique-chimie-chimie": "sparkles",
    "physique-chimie-optique-et-lumiere": "eye",
}

#: Mots-clés du nom → icône, pour les catégories créées par le fondateur.
MOTS_CLES: tuple[tuple[tuple[str, ...], str], ...] = (
    (("histoire", "passé", "patrimoine"), "history"),
    (("carte", "carto", "géo", "geo", "territoire"), "map"),
    (("sport", "collectif", "équipe", "equipe", "foot", "basket"), "trophy"),
    (("athlét", "athlet", "course", "endurance"), "activity"),
    (("santé", "sante", "bien-être", "corps"), "target"),
    (("grammaire", "conjugaison", "orthographe"), "edit"),
    (("vocabulaire", "lexique"), "book-open"),
    (("lecture", "texte", "auteur", "littérature"), "books"),
    (("conversation", "oral", "expression"), "message"),
    (("logique", "argument", "raisonnement"), "grid"),
    (("morale", "éthique", "ethique", "citoyen"), "shield-alert"),
    (("code", "algorithme", "programmation", "script"), "code"),
    (("réseau", "reseau", "internet", "web"), "wifi"),
    (("sécurité", "securite", "protection", "cyber"), "shield"),
    (("bureautique", "document", "tableur", "texte"), "file"),
    (("matériel", "materiel", "ordinateur", "machine"), "cpu"),
    (("biologie", "vivant", "cellule", "corps humain"), "activity"),
    (("écologie", "ecologie", "environnement", "nature"), "globe"),
    (("géologie", "geologie", "roche", "sol"), "layers"),
    (("mécanique", "mecanique", "moteur", "force"), "settings"),
    (("électricité", "electricite", "circuit"), "zap"),
    (("chimie", "réaction", "atome"), "sparkles"),
    (("optique", "lumière", "lumiere", "vision"), "eye"),
    (("physique", "mécanique", "mecanique"), "zap"),
    (("math", "calcul", "nombre"), "chart"),
    (("musique", "chant", "art"), "star"),
)

DEFAUT = "layers"

#: Valeurs considérées comme « pas une vraie icône » (défauts d'installation).
GENERIQUES = {"", "chip", "book", "book-open", "layers", "📘", "📚"}


#: **Seulement les cinq matières fondatrices** (créées à l'installation du
#: site). Une matière créée ensuite par le fondateur garde son emoji ou son
#: image : c'est son choix, et la V2.6 le protège.
ICONES_MATIERES: dict[str, str] = {
    "tic": "cpu",
    "histoire-geographie": "map",
    "eps": "activity",
    "anglais": "globe",
    "philosophie": "book-open",
}


def _est_nom_svg(valeur: str) -> bool:
    from .icons import SPRITE_ICONS

    return valeur in SPRITE_ICONS


def _est_emoji(valeur: str) -> bool:
    if not valeur or valeur in ("upload",):
        return False
    # un emoji ne contient aucune lettre ASCII
    return not any(c.isascii() and c.isalnum() for c in valeur)


def icone_categorie(categorie, taille: int = 16) -> str:
    """Icône SVG au trait d'une catégorie, cohérente avec le reste du site.

    Ordre de priorité :

    1. catégorie créée par le fondateur avec un **nom d'icône SVG** → cette icône ;
    2. catégorie livrée avec la plateforme (liste ci-dessus) → son icône dédiée ;
    3. catégorie créée par le fondateur avec un **emoji** → l'emoji, conservé ;
    4. sinon → icône déduite du nom, ou `layers`.
    """
    if categorie is None:
        nom, slug, stockee = "Toutes les catégories", "", ""
    else:
        nom = getattr(categorie, "name", "") or ""
        slug = getattr(categorie, "slug", "") or ""
        stockee = (getattr(categorie, "icon", "") or "").strip()

    if _est_nom_svg(stockee):
        return _svg(stockee, taille)

    icone = ICONES_CATEGORIES.get(slug)
    if icone:
        return _svg(icone, taille)

    if _est_emoji(stockee) and stockee not in GENERIQUES:
        return Markup('<span class="ic-emoji" aria-hidden="true" style="font-size:%dpx">%s</span>'
                      % (taille, escape(stockee)))

    recherche = f"{nom} {slug}".lower()
    for mots, nom_icone in MOTS_CLES:
        if any(mot in recherche for mot in mots):
            return _svg(nom_icone, taille)
    return _svg(DEFAUT, taille)


def icone_matiere(matiere, taille: int = 16) -> str:
    """Icône d'une matière, dans le style au trait du site.

    Ordre de priorité — il respecte toujours le choix du fondateur :

    1. **image envoyée** depuis la galerie (`icon = "upload"`) → l'image ;
    2. matière fondatrice (TIC, Histoire-Géographie, EPS, Anglais,
       Philosophie) → icône au trait de son thème ;
    3. icône **générique** d'installation (`book`, `chip`, `layers`…) →
       icône déduite du nom de la matière (Physique → éclair…) ;
    4. **nom d'icône SVG** choisi explicitement → cette icône ;
    5. **emoji choisi** par le fondateur → l'emoji, conservé ;
    6. sinon → `cpu`.
    """
    if matiere is None:
        return _svg("grid", taille)

    from .icons import icon_kind, render_icon

    try:
        genre = icon_kind(matiere)
    except Exception:                                    # pragma: no cover
        genre = "sprite"

    if genre == "image":
        return render_icon(matiere, taille, "cpu")

    slug = (getattr(matiere, "slug", "") or "").strip().lower()
    icone = ICONES_MATIERES.get(slug)
    if icone:
        return _svg(icone, taille)

    stockee = (getattr(matiere, "icon", "") or "").strip()
    if stockee in GENERIQUES:
        nom = (getattr(matiere, "name", "") or "").lower()
        for mots, nom_icone in MOTS_CLES:
            if any(mot in nom for mot in mots):
                return _svg(nom_icone, taille)
        return _svg("cpu", taille)

    if genre == "sprite":
        return _svg(stockee, taille)
    return render_icon(matiere, taille, "cpu")          # emoji choisi : on le garde


def _svg(nom: str, taille: int) -> str:
    return Markup(
        '<svg class="ic" width="%d" height="%d" aria-hidden="true" focusable="false">'
        '<use href="#i-%s"></use></svg>' % (taille, taille, nom)
    )


# --------------------------------------------------------------------------- #
# 2. Regroupement « intelligent » des cours
# --------------------------------------------------------------------------- #
def grouper_par_categorie(modules, categories):
    """Regroupe des cours par catégorie, dans l'ordre des catégories.

    Retourne une liste de dictionnaires :
    `{"categorie": Category | None, "cours": [...], "cle": str}`.

    * seules les catégories qui contiennent au moins un cours apparaissent ;
    * les cours sans catégorie forment le groupe « Autres cours », en dernier ;
    * aucune donnée n'est créée ni supprimée.
    """
    par_categorie: dict[int | None, list] = {}
    for module in modules:
        par_categorie.setdefault(getattr(module, "category_id", None), []).append(module)

    groupes: list[dict] = []
    for categorie in categories:
        cours = par_categorie.get(categorie.id)
        if cours:
            groupes.append({"categorie": categorie, "matiere": None, "cours": cours,
                            "cle": f"cat-{categorie.id}"})
    restants = par_categorie.get(None) or []
    if restants:
        groupes.append({"categorie": None, "matiere": None, "cours": restants,
                        "cle": "cat-autre"})
    return groupes


def grouper_par_matiere(modules, matieres):
    """Regroupe les cours par **matière** (niveau 1 de la navigation).

    Utilisé quand aucune matière n'est choisie : l'élève voit d'abord les
    grandes familles (TIC, Histoire-Géographie, EPS…), puis descend dans les
    sous-catégories d'un simple appui.
    """
    par_matiere: dict[int | None, list] = {}
    for module in modules:
        par_matiere.setdefault(getattr(module, "subject_id", None), []).append(module)

    groupes: list[dict] = []
    for matiere in matieres:
        cours = par_matiere.get(matiere.id)
        if cours:
            groupes.append({"categorie": None, "matiere": matiere, "cours": cours,
                            "cle": f"mat-{matiere.id}"})
    restants = par_matiere.get(None) or []
    if restants:
        groupes.append({"categorie": None, "matiere": None, "cours": restants, "cle": "mat-autre"})
    return groupes
