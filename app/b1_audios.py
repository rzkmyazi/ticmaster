# -*- coding: utf-8 -*-
"""Registre des enregistrements des textes de compréhension.

Un même texte peut être lu par plusieurs voix. Le registre décrit, pour chaque
bloc de compétence, les versions disponibles : voix, fichier et durée. Il est
calculé au chargement à partir des fichiers réellement présents dans
`static/audio/b1/lesen` — un fichier manquant n'apparaît donc jamais dans
l'interface, et un fichier ajouté plus tard est pris en compte au redémarrage.

Convention de nom : `<cle-du-bloc>-<voix>.mp3`, où la voix vaut `frau`,
`mann` ou `kind`.
"""

from __future__ import annotations

import os

VOIX = {
    "frau": {"libelle": "Voix de femme", "icone": "👩", "dossier": "lesen"},
    "mann": {"libelle": "Voix d'homme", "icone": "👨", "dossier": "lesen"},
    "kind": {"libelle": "Voix d'enfant", "icone": "🧒", "dossier": "lesen"},
}

_EXTENSIONS = (".mp3", ".m4a", ".ogg", ".opus")


def dossier_audio(app) -> str:
    return os.path.join(app.static_folder, "audio", "b1")


def _durees_mesurees(app) -> dict:
    """Durées réelles des fichiers, mesurées par le décodeur du navigateur.

    Le calcul dans l'en-tête MP3 s'est révélé faux (il comptait les octets
    d'une étiquette de métadonnées). Ces valeurs-là viennent de `durees.json`,
    écrit après mesure : ce qui s'affiche correspond à ce qu'on entend.
    """
    import json
    chemin = os.path.join(dossier_audio(app), "lesen", "durees.json")
    try:
        with open(chemin, encoding="utf-8") as flux:
            return json.load(flux)
    except (OSError, ValueError):
        return {}


def versions_disponibles(app, cle_bloc: str) -> list[dict]:
    """Versions audio existantes pour un bloc, dans l'ordre femme, homme, enfant."""
    base = os.path.join(dossier_audio(app), "lesen")
    mesurees = _durees_mesurees(app)
    trouvees = []
    for code, infos in VOIX.items():
        for ext in _EXTENSIONS:
            chemin = os.path.join(base, f"{cle_bloc}-{code}{ext}")
            if os.path.isfile(chemin):
                nom = f"{cle_bloc}-{code}{ext}"
                trouvees.append({
                    "voix": code,
                    "libelle": infos["libelle"],
                    "icone": infos["icone"],
                    "fichier": f"audio/b1/lesen/{nom}",
                    "duree": mesurees.get(nom),
                    "octets": os.path.getsize(chemin),
                })
                break
    return trouvees


def registre(app, blocs: list[dict]) -> dict[str, list[dict]]:
    """Dict {cle_bloc: [versions]} pour tous les blocs fournis."""
    return {b["cle"]: versions_disponibles(app, b["cle"]) for b in blocs}


def inventaire(app) -> dict:
    """État global du fonds audio : utile pour un écran d'administration."""
    base = os.path.join(dossier_audio(app), "lesen")
    par_voix = {code: 0 for code in VOIX}
    total_octets = 0
    if os.path.isdir(base):
        for nom in os.listdir(base):
            for code in VOIX:
                if nom.endswith(f"-{code}.mp3"):
                    par_voix[code] += 1
                    total_octets += os.path.getsize(os.path.join(base, nom))
    return {"par_voix": par_voix, "total_octets": total_octets}
