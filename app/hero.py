# -*- coding: utf-8 -*-
"""V3.6 build 1.005.7 — bannière d'accueil (hero image) — Aupairworld MADA.

Le fondateur veut pouvoir changer lui-même la grande image de la page
d'accueil, depuis son téléphone, sans toucher au code :

    SUPER ADMIN → Gestion des images → Bannière d'accueil
    « + Téléverser une image » → cadrer → « Publier les modifications »

Principes retenus (ils découlent de l'architecture existante, ils ne la
contredisent pas) :

1. **Une seule source de vérité.** Les octets de l'image vivent en base
   (``hero_images``), comme les avatars et les images des univers visuels :
   un redéploiement Render ne les efface pas. Seule l'URL est calculée.
2. **Brouillon puis publication.** Téléverser ne change rien pour les
   visiteurs : l'image reste en ``draft`` jusqu'à « Publier ». On peut donc
   essayer un cadrage, un titre, une couleur… sans risque.
3. **Rien n'est perdu.** Chaque publication archive l'image précédente ;
   « Restaurer » la remet en ligne, « Supprimer » n'efface que les archives.
4. **Un seul module de rendu.** Le site public et l'aperçu de l'admin utilisent
   le même gabarit ``partials/hero_banner.html`` : ce que le fondateur voit en
   aperçu est exactement ce que verront les visiteurs.

Ce module ne gère que la bannière : il ne touche ni aux événements visuels, ni
aux autres images (avatars, actualités, univers).
"""
from __future__ import annotations

import hashlib
import io
import re
from datetime import datetime

from flask import current_app, g

from .extensions import db
from .models import HeroImage, Setting, utcnow

# ---------------------------------------------------------------------------
# Réglages : une clé par paramètre, en base, avec des valeurs par défaut sûres
# ---------------------------------------------------------------------------
PREFIXE = "hero_"
PREFIXE_BROUILLON = "hero_draft_"

#: Valeurs par défaut de la bannière (aucune image → rien ne s'affiche).
DEFAUTS: dict[str, str] = {
    "enabled": "0",
    "title": "",
    "subtitle": "",
    "button_label": "",
    "button_url": "",
    "text_color": "#ffffff",
    "text_position": "left",       # left | center | right
    "overlay": "gradient",         # none | soft | dark | gradient
    "height": "440",               # ordinateur, en pixels
    "height_mobile": "320",        # téléphone, en pixels
    # Cadrage : réglage à part entière, donc soumis au brouillon comme le reste.
    # (Les colonnes de `hero_images` gardent le cadrage mémorisé de l'image.)
    "focus_x": "50",
    "focus_y": "50",
    "zoom": "100",
    "focus_x_mobile": "50",
    "focus_y_mobile": "50",
    "zoom_mobile": "100",
    "version": "0",
}

POSITIONS = ("left", "center", "right")
SUPERPOSITIONS = {
    "none": "Aucune superposition",
    "soft": "Voile léger",
    "dark": "Superposition sombre",
    "gradient": "Dégradé (recommandé)",
}
HAUTEUR_MIN, HAUTEUR_MAX = 180, 900
TAILLE_MAX_OCTETS = 8 * 1024 * 1024        # 8 Mo reçus, avant optimisation
LARGEUR_MAX = 2200                          # redimensionnement à l'enregistrement
SEUIL_COMPRESSION = 320 * 1024              # au-delà : conversion WebP

_HEX = re.compile(r"^#[0-9a-fA-F]{6}$")
_MIME = {
    "png": "image/png",
    "jpg": "image/jpeg",
    "jpeg": "image/jpeg",
    "webp": "image/webp",
    "gif": "image/gif",
}


# ---------------------------------------------------------------------------
# Lecture / écriture des réglages
# ---------------------------------------------------------------------------
def _cle(nom: str, brouillon: bool) -> str:
    return (PREFIXE_BROUILLON if brouillon else PREFIXE) + nom


def _lire(nom: str, brouillon: bool) -> str:
    return Setting.get(_cle(nom, brouillon), DEFAUTS.get(nom, ""))


def reglages(brouillon: bool = False) -> dict:
    """Réglages prêts à l'emploi (valeurs converties et bornées)."""
    brut = {nom: _lire(nom, brouillon) for nom in DEFAUTS}
    return {
        "enabled": brut["enabled"] == "1",
        "title": brut["title"][:120],
        "subtitle": brut["subtitle"][:240],
        "button_label": brut["button_label"][:40],
        "button_url": brut["button_url"][:300],
        "text_color": brut["text_color"] if _HEX.match(brut["text_color"]) else "#ffffff",
        "text_position": brut["text_position"] if brut["text_position"] in POSITIONS else "left",
        "overlay": brut["overlay"] if brut["overlay"] in SUPERPOSITIONS else "gradient",
        "height": _entier(brut["height"], 440, HAUTEUR_MIN, HAUTEUR_MAX),
        "height_mobile": _entier(brut["height_mobile"], 320, HAUTEUR_MIN, HAUTEUR_MAX),
        "focus_x": _entier(brut["focus_x"], 50, 0, 100),
        "focus_y": _entier(brut["focus_y"], 50, 0, 100),
        "zoom": _entier(brut["zoom"], 100, 100, 250),
        "focus_x_mobile": _entier(brut["focus_x_mobile"], 50, 0, 100),
        "focus_y_mobile": _entier(brut["focus_y_mobile"], 50, 0, 100),
        "zoom_mobile": _entier(brut["zoom_mobile"], 100, 100, 250),
        "version": _entier(brut["version"], 0, 0, 10 ** 9),
    }


CHAMPS_CADRAGE = ("focus_x", "focus_y", "zoom", "focus_x_mobile", "focus_y_mobile", "zoom_mobile")
CHAMPS_REGLAGES = tuple(nom for nom in DEFAUTS if nom not in ("version",) + CHAMPS_CADRAGE)


def jamais_configuree() -> bool:
    """Vrai tant qu'aucun réglage n'a été enregistré (première utilisation).

    Dans ce cas seulement, téléverser une image active la bannière : sans cela
    le fondateur verrait « enregistré » sans rien voir apparaître, et croirait
    à une panne.
    """
    return not (Setting.query.filter(Setting.key.in_(
        [PREFIXE + "enabled", PREFIXE_BROUILLON + "enabled"])).first())


def formulaire_reglages(donnees) -> bool:
    """Le formulaire porte-t-il des réglages (et pas seulement une image) ?

    Un téléversement ne contient que ``image``, ``alt`` et le jeton CSRF : dans
    ce cas il ne faut surtout pas réécrire les réglages avec des valeurs vides.
    """
    return any(nom in donnees for nom in CHAMPS_REGLAGES)


def enregistrer_reglages(donnees: dict, brouillon: bool = True) -> list[str]:
    """Écrit les réglages. Retourne la liste des corrections appliquées."""
    avertissements: list[str] = []

    def poser(nom: str, valeur: str) -> None:
        Setting.set(_cle(nom, brouillon), str(valeur))

    poser("enabled", "1" if donnees.get("enabled") else "0")

    poser("title", (donnees.get("title") or "").strip()[:120])
    poser("subtitle", (donnees.get("subtitle") or "").strip()[:240])
    poser("button_label", (donnees.get("button_label") or "").strip()[:40])

    url = (donnees.get("button_url") or "").strip()
    if url and not (url.startswith("/") or url.startswith("https://")):
        avertissements.append("Le lien du bouton doit commencer par « / » ou « https:// » : il a été ignoré.")
        url = ""
    poser("button_url", url[:300])

    couleur = (donnees.get("text_color") or "#ffffff").strip()
    if not _HEX.match(couleur):
        avertissements.append("Couleur de texte invalide : blanc utilisé.")
        couleur = "#ffffff"
    poser("text_color", couleur.lower())

    position = donnees.get("text_position") or "left"
    if position not in POSITIONS:
        position = "left"
    poser("text_position", position)

    superposition = donnees.get("overlay") or "gradient"
    if superposition not in SUPERPOSITIONS:
        superposition = "gradient"
    poser("overlay", superposition)

    poser("height", _entier(donnees.get("height"), 440, HAUTEUR_MIN, HAUTEUR_MAX))
    poser("height_mobile", _entier(donnees.get("height_mobile"), 320, HAUTEUR_MIN, HAUTEUR_MAX))

    # Cadrage : on part des valeurs brouillon existantes quand le formulaire ne
    # les porte pas (sinon le zoom reviendrait à 100 % à chaque enregistrement).
    actuelles = reglages(brouillon)
    poser("focus_x", _entier(donnees.get("focus_x"), actuelles["focus_x"], 0, 100))
    poser("focus_y", _entier(donnees.get("focus_y"), actuelles["focus_y"], 0, 100))
    poser("zoom", _entier(donnees.get("zoom"), actuelles["zoom"], 100, 250))
    poser("focus_x_mobile", _entier(donnees.get("focus_x_mobile"), actuelles["focus_x_mobile"], 0, 100))
    poser("focus_y_mobile", _entier(donnees.get("focus_y_mobile"), actuelles["focus_y_mobile"], 0, 100))
    poser("zoom_mobile", _entier(donnees.get("zoom_mobile"), actuelles["zoom_mobile"], 100, 250))

    # Le bouton sans libellé (ou sans lien) ne s'affiche pas : on le signale.
    if (donnees.get("button_label") or "").strip() and not url:
        avertissements.append("Bouton sans lien : il ne sera pas affiché.")
    return avertissements


def _entier(valeur, defaut: int, mini: int, maxi: int) -> int:
    try:
        n = int(str(valeur).strip())
    except (TypeError, ValueError):
        return defaut
    return max(mini, min(maxi, n))


# ---------------------------------------------------------------------------
# Images
# ---------------------------------------------------------------------------
def image_courante() -> HeroImage | None:
    return HeroImage.query.filter_by(status="current").order_by(HeroImage.published_at.desc()).first()


def image_brouillon() -> HeroImage | None:
    return HeroImage.query.filter_by(status="draft").order_by(HeroImage.created_at.desc()).first()


def archives(limite: int = 12) -> list[HeroImage]:
    return (HeroImage.query.filter_by(status="archive")
            .order_by(HeroImage.published_at.desc().nullslast(), HeroImage.created_at.desc())
            .limit(limite).all())


def url_image(image: HeroImage | None, brouillon: bool = False) -> str:
    """URL de service d'une image (empreintée par la version pour le cache)."""
    if image is None:
        return ""
    if brouillon or image.status != "current":
        # Aperçu : jamais mis en cache, et réservé au fondateur.
        return f"/admin/images/banniere/apercu-image/{image.id}"
    version = reglages()["version"]
    return f"/banniere/image?v={version}-{image.id}"


def vue(brouillon: bool = False, forcer: bool = False) -> dict | None:
    """Tout ce qu'il faut au gabarit pour peindre la bannière.

    Retourne ``None`` si la bannière est désactivée ou sans image : dans ce cas
    la page d'accueil reste exactement telle qu'avant. ``forcer`` sert à
    l'aperçu du fondateur : il voit son image même avant activation.
    """
    parametres = reglages(brouillon)
    image = image_brouillon() if brouillon else image_courante()
    if brouillon and image is None:
        image = image_courante()
    if image is None or not image.data:
        return None
    if not parametres["enabled"] and not forcer:
        return None
    return {
        **parametres,
        "image": {
            "url": url_image(image, brouillon=brouillon),
            "alt": image.alt or "Bannière de TIC MASTER",
            "width": image.width or 0,
            "height": image.height or 0,
            # Le cadrage affiché est celui des réglages : modifier le brouillon
            # ne déplace donc jamais l'image vue par les visiteurs.
            "focus_x": parametres["focus_x"],
            "focus_y": parametres["focus_y"],
            "zoom": parametres["zoom"],
            "focus_x_mobile": parametres["focus_x_mobile"],
            "focus_y_mobile": parametres["focus_y_mobile"],
            "zoom_mobile": parametres["zoom_mobile"],
        },
    }


# ---------------------------------------------------------------------------
# Optimisation (Pillow si présent, sinon conservation de l'original)
# ---------------------------------------------------------------------------
def pillow_disponible() -> bool:
    try:
        import PIL  # noqa: F401
        return True
    except Exception:
        return False


def optimiser(donnees: bytes) -> tuple[bytes, str, int, int]:
    """Réduit et compresse l'image reçue. Retourne (octets, mime, largeur, hauteur).

    Sans Pillow (hébergeur qui ne l'a pas), l'image est conservée telle quelle :
    la bannière fonctionne quand même, on perd seulement l'allègement
    automatique. Le fondateur voit cet état dans l'interface.
    """
    try:
        from PIL import Image, ImageOps
    except Exception:
        largeur, hauteur = dimensions(donnees)
        return donnees, _mime_de(donnees), largeur, hauteur

    try:
        image = Image.open(io.BytesIO(donnees))
        image.load()
        image = ImageOps.exif_transpose(image)      # photos de téléphone à l'endroit
        if image.mode not in ("RGB", "RGBA"):
            image = image.convert("RGBA" if "A" in image.getbands() else "RGB")
        largeur, hauteur = image.size
        if largeur > LARGEUR_MAX:
            ratio = LARGEUR_MAX / float(largeur)
            image = image.resize((LARGEUR_MAX, max(1, int(hauteur * ratio))), Image.LANCZOS)
            largeur, hauteur = image.size
        sortie = io.BytesIO()
        entree = _mime_de(donnees)
        # Règle importante : une **photo** (JPEG, WebP) ne doit jamais repartir en
        # PNG. Le PNG est sans perte : une photo JPEG de 150 Ko y pèserait plus
        # d'1 Mo. On garde donc le WebP pour toute photo ; le PNG n'est utilisé
        # que pour une petite image déjà PNG (capture d'écran, logo).
        if entree in ("image/jpeg", "image/webp") or len(donnees) > SEUIL_COMPRESSION:
            image.save(sortie, format="WEBP", quality=84, method=4)
            mime = "image/webp"
        elif entree == "image/png":
            image.save(sortie, format="PNG", optimize=True)
            mime = "image/png"
        else:
            # GIF (ou format rare) : on ne dégrade rien, l'original reste.
            return donnees, entree, *dimensions(donnees)

        compresse = sortie.getvalue()
        if len(compresse) >= len(donnees):
            # Le résultat pèse plus lourd que l'original : on garde l'original.
            return donnees, entree, *dimensions(donnees)
        return compresse, mime, largeur, hauteur
    except Exception:
        largeur, hauteur = dimensions(donnees)
        return donnees, _mime_de(donnees), largeur, hauteur


def _mime_de(donnees: bytes) -> str:
    if donnees.startswith(b"\x89PNG\r\n\x1a\n"):
        return "image/png"
    if donnees.startswith(b"\xff\xd8\xff"):
        return "image/jpeg"
    if donnees[:4] == b"RIFF" and donnees[8:12] == b"WEBP":
        return "image/webp"
    if donnees[:6] in (b"GIF87a", b"GIF89a"):
        return "image/gif"
    return "application/octet-stream"


def mime_autorise(donnees: bytes) -> bool:
    """Vérification **du contenu réel**, pas du nom de fichier."""
    return _mime_de(donnees) in ("image/png", "image/jpeg", "image/webp", "image/gif")


def dimensions(donnees: bytes) -> tuple[int, int]:
    """Largeur et hauteur lues dans l'en-tête (sans dépendance à Pillow)."""
    try:
        if donnees.startswith(b"\x89PNG\r\n\x1a\n") and len(donnees) > 24:
            return (int.from_bytes(donnees[16:20], "big"),
                    int.from_bytes(donnees[20:24], "big"))
        if donnees[:4] == b"RIFF" and donnees[8:12] == b"WEBP":
            # VP8X : dimensions sur 24 bits à l'offset 24 ; VP8/VP8L : blocs classiques
            if donnees[12:16] == b"VP8X" and len(donnees) > 30:
                largeur = 1 + int.from_bytes(donnees[24:27], "little")
                hauteur = 1 + int.from_bytes(donnees[27:30], "little")
                return largeur, hauteur
            if donnees[12:16] == b"VP8 " and len(donnees) > 30:
                largeur = int.from_bytes(donnees[26:28], "little") & 0x3FFF
                hauteur = int.from_bytes(donnees[28:30], "little") & 0x3FFF
                return largeur, hauteur
        if donnees.startswith(b"\xff\xd8"):
            i = 2
            while i < len(donnees) - 9:
                if donnees[i] != 0xFF:
                    i += 1
                    continue
                marqueur = donnees[i + 1]
                if marqueur in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB):
                    hauteur = int.from_bytes(donnees[i + 5:i + 7], "big")
                    largeur = int.from_bytes(donnees[i + 7:i + 9], "big")
                    return largeur, hauteur
                if marqueur in (0xD8, 0xD9) or 0xD0 <= marqueur <= 0xD7:
                    i += 2
                    continue
                longueur = int.from_bytes(donnees[i + 2:i + 4], "big")
                i += 2 + longueur
    except Exception:
        pass
    return 0, 0


def empreinte(donnees: bytes) -> str:
    return hashlib.sha256(donnees).hexdigest()


# ---------------------------------------------------------------------------
# Téléversement, publication, restauration
# ---------------------------------------------------------------------------
class ErreurBanniere(Exception):
    """Refus lisible par le fondateur (taille, format, contenu…)."""


def televerser(octets: bytes, nom_fichier: str, alt: str = "") -> HeroImage:
    """Enregistre une image en **brouillon** (rien ne change sur le site public)."""
    if not octets:
        raise ErreurBanniere("Aucun fichier reçu.")
    if len(octets) > TAILLE_MAX_OCTETS:
        raise ErreurBanniere(
            f"Image trop lourde : {len(octets) / 1024 / 1024:.1f} Mo. "
            f"Maximum {TAILLE_MAX_OCTETS // 1024 // 1024} Mo avant optimisation.")
    if not mime_autorise(octets):
        raise ErreurBanniere(
            "Ce fichier n'est pas une image valide (JPG, PNG ou WebP attendu). "
            "Le contenu réel est vérifié, pas seulement l'extension.")

    # Optimisation d'abord : la déduplication doit comparer ce qui sera
    # réellement stocké. Avec Pillow, une même photo donne toujours les mêmes
    # octets en sortie — comparer l'original ne détecterait jamais le doublon.
    compresse, mime, largeur, hauteur = optimiser(octets)

    # Déduplication : si la même image est déjà la bannière courante, on le dit.
    courant = image_courante()
    if courant is not None and courant.data and empreinte(courant.data) == empreinte(compresse):
        raise ErreurBanniere("Cette image est déjà la bannière en ligne : inutile de la téléverser à nouveau.")

    # Une seule version de travail : la nouvelle remplace le brouillon précédent.
    ancien = image_brouillon()
    if ancien is not None:
        db.session.delete(ancien)
    nom_propre = _nom_sur(nom_fichier)
    image = HeroImage(
        data=compresse,
        mime=mime,
        filename=nom_propre,
        size=len(compresse),
        original_size=len(octets),
        width=largeur,
        height=hauteur,
        alt=(alt or "").strip()[:200] or "Bannière de TIC MASTER",
        status="draft",
        created_at=utcnow(),
        created_by=getattr(getattr(g, "user", None), "username", ""),
    )
    db.session.add(image)
    db.session.commit()
    return image


def _nom_sur(nom: str) -> str:
    """Nom d'origine conservé pour l'affichage, expurgé de tout caractère actif."""
    nom = (nom or "image").replace("\\", "/").split("/")[-1]
    nom = re.sub(r"[^A-Za-z0-9._-]", "_", nom)[:120]
    return nom or "image"


def enregistrer_cadrage(donnees: dict, brouillon: bool = True) -> None:
    """Écrit **uniquement** les six réglages de cadrage.

    Un téléversement ne doit jamais toucher au titre, au bouton ni à
    l'activation : seuls les champs réellement fournis sont pris en compte, les
    autres gardent leur valeur.
    """
    actuelles = reglages(brouillon)
    bornes = {
        "focus_x": (0, 100), "focus_y": (0, 100), "zoom": (100, 250),
        "focus_x_mobile": (0, 100), "focus_y_mobile": (0, 100), "zoom_mobile": (100, 250),
    }
    for nom, (mini, maxi) in bornes.items():
        Setting.set(_cle(nom, brouillon),
                    str(_entier(donnees.get(nom), actuelles[nom], mini, maxi)))


def maj_cadrage(image: HeroImage, donnees: dict, brouillon: bool = True) -> None:
    """Applique le cadrage reçu au **brouillon** de la bannière.

    Le cadrage vit dans les réglages (clés ``hero_draft_focus_*``), pas sur
    l'image : sans cela, déplacer l'image dans l'éditeur modifierait aussitôt
    le site public, alors que rien n'a été publié. L'image garde une copie du
    cadrage au moment de la publication, pour la mémoire des archives.
    """
    enregistrer_cadrage(donnees, brouillon=brouillon)
    courant = reglages(brouillon)
    image.focus_x = courant["focus_x"]
    image.focus_y = courant["focus_y"]
    image.zoom = courant["zoom"]
    image.focus_x_mobile = courant["focus_x_mobile"]
    image.focus_y_mobile = courant["focus_y_mobile"]
    image.zoom_mobile = courant["zoom_mobile"]
    alt = (donnees.get("alt") or "").strip()[:200]
    if alt:
        image.alt = alt


def publier() -> tuple[bool, str]:
    """Rend le brouillon visible par tout le monde. L'ancienne image est archivée."""
    brouillon = image_brouillon()
    courant = image_courante()
    if brouillon is None and courant is None:
        return False, "Aucune image à publier : téléversez d'abord une bannière."

    if brouillon is not None:
        if courant is not None:
            courant.status = "archive"
        brouillon.status = "current"
        brouillon.published_at = utcnow()
        resume = "nouvelle image publiée"

    # Les réglages du brouillon deviennent les réglages publics.
    for nom in DEFAUTS:
        if nom == "version":
            continue
        Setting.set(PREFIXE + nom, Setting.get(PREFIXE_BROUILLON + nom, DEFAUTS.get(nom, "")))

    nouvelle_version = reglages()["version"] + 1
    Setting.set(PREFIXE + "version", str(nouvelle_version))
    db.session.commit()
    return True, resume if brouillon is not None else "réglages publiés"


def restaurer(image_id: int) -> tuple[bool, str]:
    """Remet en ligne une image archivée (l'image courante part en archive)."""
    cible = db.session.get(HeroImage, image_id)
    if cible is None or cible.status != "archive":
        return False, "Cette image n'est pas dans les archives."
    courant = image_courante()
    if courant is not None:
        courant.status = "archive"
    cible.status = "current"
    cible.published_at = utcnow()
    # L'ancienne image retrouve le cadrage avec lequel elle avait été publiée.
    for nom in ("focus_x", "focus_y", "zoom", "focus_x_mobile", "focus_y_mobile", "zoom_mobile"):
        valeur = getattr(cible, nom, None)
        if valeur is not None:
            Setting.set(PREFIXE + nom, str(valeur))
    Setting.set(PREFIXE + "version", str(reglages()["version"] + 1))
    db.session.commit()
    return True, f"image du {cible.published_at.strftime('%d/%m/%Y %H:%M')} remise en ligne"


def supprimer(image_id: int) -> tuple[bool, str]:
    """Supprime une **archive**. L'image en ligne et le brouillon sont protégés."""
    cible = db.session.get(HeroImage, image_id)
    if cible is None:
        return False, "Image introuvable."
    if cible.status != "archive":
        return False, "Seules les images archivées peuvent être supprimées."
    db.session.delete(cible)
    db.session.commit()
    return True, "image archivée supprimée"


def abandonner_brouillon() -> bool:
    brouillon = image_brouillon()
    if brouillon is None:
        return False
    db.session.delete(brouillon)
    db.session.commit()
    return True


def etat() -> dict:
    """Résumé pour le tableau de bord et pour les tests."""
    courant = image_courante()
    brouillon = image_brouillon()
    parametres = reglages()
    return {
        "courante": courant,
        "brouillon": brouillon,
        "archives": archives(),
        "reglages": parametres,
        "reglages_brouillon": reglages(True),
        "en_ligne": bool(parametres["enabled"] and courant),
        "version": parametres["version"],
        "pillow": pillow_disponible(),
        "modifie": _brouillon_actif(),
    }


def _brouillon_actif() -> bool:
    """Y a-t-il quelque chose à publier (image ou réglages différents) ?"""
    if image_brouillon() is not None:
        return True
    publies = reglages()
    brouillon = reglages(True)
    return any(publies[nom] != brouillon[nom] for nom in DEFAUTS if nom != "version")


def date_lisible(valeur: datetime | None) -> str:
    if not valeur:
        return "—"
    offset = current_app.config.get("TZ_OFFSET", 0)
    from datetime import timedelta
    return (valeur + timedelta(hours=offset)).strftime("%d/%m/%Y à %H:%M")
