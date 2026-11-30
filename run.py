# -*- coding: utf-8 -*-
"""Lancement local — TIC MASTER Aupairworld MADA."""
import os

from app import create_app

app = create_app(os.environ.get("FLASK_CONFIG"))  # None => lit FLASK_ENV

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    # En local (Termux, ordinateur), recharger les gabarits à chaque requête :
    # on modifie une page et on rafraîchit le navigateur, sans relancer le serveur.
    # En production, PythonAnywhere/Render utilisent wsgi.py : ce réglage ne s'applique pas.
    app.config["TEMPLATES_AUTO_RELOAD"] = True
    app.jinja_env.auto_reload = True
    app.run(host="0.0.0.0", port=port, debug=app.config.get("DEBUG", False), use_reloader=False)
