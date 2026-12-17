# -*- coding: utf-8 -*-
"""Application des correctifs d'intégration du parcours A2.1 — TIC MASTER.

Ce script s'exécute **dans le dépôt `rzkmyazi/ticmaster`** (à la racine), pas
dans ce dépôt de portail. Il est conservé ici, en archive : la copie du
2026-12-17 est **déjà appliquée** dans `ticmaster` (commit « A2 1.062.0 »), et
il sert de filet si la copie doit être refaite sur une base plus ancienne.
Il applique les trois modifications d'intégration :

1. `app/__init__.py` — enregistrement du blueprint `a2` + graine de contenu ;
2. `app/blueprints/allemagne.py` — la page « Mes cours d'allemand » fournit
   `acces_a2` ;
3. `app/templates/allemagne/cours.html` — carte d'entrée du parcours A2.1.

Chaque remplacement est **ancré** : si le texte attendu n'est pas trouvé, le
script s'arrête avec un message clair plutôt que d'écrire n'importe où. Il est
**idempotent** : relancer après une application ne double rien.

Rien d'autre n'est touché : aucune table, aucune route, aucun gabarit existant
n'est modifié. Les tables du parcours A2.1 sont propres (`a2_`).
"""
from __future__ import annotations

import sys
from pathlib import Path


def _racine() -> Path:
    """Remonte jusqu'à la racine de l'application (celle qui contient `app/`).

    Le script vit désormais dans `docs/a2/patches/` du dépôt ticmaster, alors
    qu'il était à `a2-programme/app/patches/` dans le dépôt portail. La racine
    n'est donc plus `parents[1]` : on la cherche pour que le script reste
    exécutable d'où qu'on le lance.
    """
    for candidat in [Path.cwd(), *Path(__file__).resolve().parents]:
        if (candidat / "app" / "__init__.py").is_file() and \
                (candidat / "app" / "blueprints").is_dir():
            return candidat
    raise SystemExit("Racine de ticmaster introuvable (app/__init__.py absent).")


RACINE = _racine()


def _patch(chemin: str, ancien: str, nouveau: str, marque: str) -> bool:
    """Remplace `ancien` par `nouveau` dans `chemin`. Idempotent."""
    fichier = RACINE / chemin
    texte = fichier.read_text(encoding="utf-8")
    if nouveau.strip() in texte:
        print(f"  ✓ {marque} — déjà appliqué")
        return True
    if ancien not in texte:
        print(f"  ✗ {marque} — ancre introuvable dans {chemin}", file=sys.stderr)
        print("    Cherché :\n" + ancien, file=sys.stderr)
        return False
    fichier.write_text(texte.replace(ancien, nouveau, 1), encoding="utf-8")
    print(f"  ✓ {marque} — appliqué ({chemin})")
    return True


# ---------------------------------------------------------------------------
# 1. app/__init__.py — blueprint + graine
# ---------------------------------------------------------------------------
INIT_BLUEPRINT = '''    # Build 1.056.0 — PARCOURS D'ALLEMAND A1 : les douze chapitres du niveau,
    # leurs leçons et leurs exercices, sous /allemagne/a1. Deux espaces
    # strictement séparés (LEÇON / EXERCICE). Tables propres (`a1_`), routes
    # propres : rien de l'existant n'est modifié.
    from .blueprints.a1 import bp as a1_bp
    app.register_blueprint(a1_bp)
'''
INIT_BLUEPRINT_NOUVEAU = INIT_BLUEPRINT + '''
    # Build 1.062.0 — PARCOURS D'ALLEMAND A2.1 : les quatorze unités du manuel
    # Pluspunkt Deutsch (Leben in Deutschland, Teilband 1), les stations de
    # révision et HÖREN UND AUSSPRACHE, sous /allemagne/a2. Tables propres
    # (`a2_`), gabarits propres, garde d'accès par niveau : rien de l'existant
    # n'est modifié.
    from .blueprints.a2 import bp as a2_bp
    app.register_blueprint(a2_bp)
'''

INIT_SEEDER = '''                # Build 1.056.0 — contenu du parcours A1. Mêmes garanties :
                # idempotent, non destructeur, aucune progression touchée.
                if not app.config.get("TESTING"):
                    try:
                        from .a1_chargement import charger_programme as charger_a1

                        bilan_a1 = charger_a1()
                        app.logger.info(
                            "Parcours A1 chargé : %s modules, %s leçons, %s exercices",
                            bilan_a1.get("modules"), bilan_a1["lecons"],
                            bilan_a1["exercices"])
                    except Exception:  # pragma: no cover
                        app.logger.exception("Chargement du parcours A1 ignoré")
'''
INIT_SEEDER_NOUVEAU = INIT_SEEDER + '''
                # Build 1.062.0 — contenu du parcours A2.1. Mêmes garanties :
                # idempotent, non destructeur, progression jamais touchée.
                if not app.config.get("TESTING"):
                    try:
                        from .a2_chargement import charger_programme as charger_a2

                        bilan_a2 = charger_a2()
                        app.logger.info(
                            "Parcours A2.1 chargé : %s modules, %s leçons, "
                            "%s exercices, %s évaluations",
                            bilan_a2.get("modules"), bilan_a2["lecons"],
                            bilan_a2["exercices"], bilan_a2["evaluations"])
                    except Exception:  # pragma: no cover
                        app.logger.exception("Chargement du parcours A2.1 ignoré")
'''

# ---------------------------------------------------------------------------
# 2. app/blueprints/allemagne.py — accès A2 pour la page des cours
# ---------------------------------------------------------------------------
BP_MES_COURS = '''@bp.route("/cours")
@login_required
def mes_cours():
    etat = _etat(g.user.id)
    return render_template("allemagne/cours.html", etat=etat, niveaux=cours.NIVEAUX,
                           onglet="cours")'''
BP_MES_COURS_NOUVEAU = '''@bp.route("/cours")
@login_required
def mes_cours():
    etat = _etat(g.user.id)
    # Build 1.062.0 — la carte A2.1 n'apparaît que pour les comptes autorisés
    # (niveau A2 ou administrateur). La garde est côté serveur : la carte est
    # un raccourci, pas une porte.
    from ..a2_acces import autorise_niveau as acces_a2
    return render_template("allemagne/cours.html", etat=etat, niveaux=cours.NIVEAUX,
                           onglet="cours", acces_a2=acces_a2(g.user))'''

# ---------------------------------------------------------------------------
# 3. app/templates/allemagne/cours.html — feuille de style + carte A2.1
# ---------------------------------------------------------------------------
CSS_A1 = '''<link rel="stylesheet" href="{{ url_for('static', filename='css/a1.css') }}">'''
CSS_A2 = CSS_A1 + '''
<link rel="stylesheet" href="{{ url_for('static', filename='css/a2.css') }}">'''

CARTE_A1 = '''<a class="a1-entree" href="{{ url_for('a1.accueil') }}">
  <span class="a1-entree-ic" aria-hidden="true">📘</span>
  <span class="a1-entree-texte">
    <strong>Parcours A1 complet — 12 chapitres</strong>
    <em>Leçons · Exercices · Révisions · Évaluations</em>
  </span>
  <span class="a1-entree-cta">Ouvrir →</span>
</a>'''
CARTE_A2 = CARTE_A1 + '''
{% if acces_a2 %}
<a class="a2-entree" href="{{ url_for('a2.accueil') }}">
  <span class="a2-entree-ic" aria-hidden="true">📗</span>
  <span class="a2-entree-texte">
    <strong>Parcours A2.1 complet — 14 unités</strong>
    <em>Leçons · Exercices · Révisions · Évaluations · Prononciation</em>
  </span>
  <span class="a2-entree-cta">Ouvrir →</span>
</a>
{% endif %}'''


def main() -> int:
    print("Application des correctifs A2.1 dans", RACINE)
    ok = True
    ok &= _patch("app/__init__.py", INIT_BLUEPRINT, INIT_BLUEPRINT_NOUVEAU,
                 "blueprint a2 enregistré")
    ok &= _patch("app/__init__.py", INIT_SEEDER, INIT_SEEDER_NOUVEAU,
                 "graine A2.1 enregistrée")
    ok &= _patch("app/blueprints/allemagne.py", BP_MES_COURS, BP_MES_COURS_NOUVEAU,
                 "page « Mes cours » → acces_a2")
    ok &= _patch("app/templates/allemagne/cours.html", CSS_A1, CSS_A2,
                 "feuille a2.css chargée")
    ok &= _patch("app/templates/allemagne/cours.html", CARTE_A1, CARTE_A2,
                 "carte A2.1 ajoutée")
    if not ok:
        print("\nUn ancrage est introuvable : le dépôt a peut-être changé.",
              file=sys.stderr)
        return 1
    print("\nTerminé. Penser à :")
    print("  1. copier le dossier a2-programme/app/… dans l'application ;")
    print("  2. relancer le serveur (les tables a2_* sont créées au démarrage) ;")
    print("  3. vérifier : flask verifier-a2  (ou le test tests/test_a2_1062.py).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
