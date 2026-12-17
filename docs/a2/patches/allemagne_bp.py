{#- ============================================================================
    PATCH — blueprint allemagne (app/blueprints/allemagne.py)

    Fournit à la page « Mes cours d'allemand » la variable `acces_a2` qui
    conditionne l'affichage de la carte d'entrée du parcours A2.1.

    Fichier : app/blueprints/allemagne.py
    Fonction : mes_cours()  (route /allemagne/cours)

    ANCIEN :
        @bp.route("/cours")
        @login_required
        def mes_cours():
            etat = _etat(g.user.id)
            return render_template("allemagne/cours.html", etat=etat, niveaux=cours.NIVEAUX,
                                   onglet="cours")

    NOUVEAU :
        @bp.route("/cours")
        @login_required
        def mes_cours():
            etat = _etat(g.user.id)
            from ..a2_acces import autorise_niveau
            acces_a2 = autorise_niveau(g.user)
            return render_template("allemagne/cours.html", etat=etat, niveaux=cours.NIVEAUX,
                                   onglet="cours", acces_a2=acces_a2)

    NB — accès : `autorise_niveau(user)` renvoie True pour un compte deutsch de
    niveau A2 ou pour un administrateur ; False pour A1, B1, B2 et pour toute
    personne sans le rôle deutsch. La carte A2 n'apparaît donc que pour les
    comptes autorisés. La page elle-même reste accessible à tous (elle liste
    les parcours, certains verrouillés) : la carte est un raccourci, pas une
    porte — toutes les routes du parcours A2 restent protégées par
    app/a2_acces.py, y compris par URL directe.
    ============================================================================ #}
