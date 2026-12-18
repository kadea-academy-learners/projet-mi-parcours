"""Point d'entrée de l'application (fabrique d'application Flask).

Lancer en local :  flask --app app run --debug
"""

import os

from flask import Flask, render_template

from config import Config


def create_app(config_class=Config):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_class)
    os.makedirs(app.instance_path, exist_ok=True)

    if not app.config.get("SECRET_KEY") or app.config["SECRET_KEY"] == "a-remplacer":
        raise RuntimeError(
            "SECRET_KEY manquante : copie .env.example en .env et renseigne une vraie clé."
        )

    # Base de données : connexion par requête et commande « flask init-db »
    from . import db

    db.init_app(app)

    # Commandes en terminal (création du compte administrateur, etc.)
    from . import commandes

    commandes.init_app(app)

    # À FAIRE (module 6) : activer la protection CSRF sur tous les formulaires.
    # Doc : https://flask-wtf.readthedocs.io/en/stable/csrf/

    # Blueprints : un fichier par partie de l'application
    from .routes import api, auth, principal

    app.register_blueprint(principal.bp)
    app.register_blueprint(auth.bp)
    app.register_blueprint(api.bp)

    enregistrer_pages_erreur(app)
    return app


def enregistrer_pages_erreur(app):
    """Pages d'erreur propres. L'exemple du 404 est fourni ; à toi le 400 et le 403."""

    @app.errorhandler(404)
    def page_introuvable(erreur):
        return render_template("erreurs/404.html"), 404

    # À FAIRE (module 4) : gérer 400 et 403 avec leurs gabarits (erreurs/400.html, erreurs/403.html).
    # À FAIRE (module 6) : pour les routes /api/..., renvoyer l'erreur en JSON plutôt qu'en HTML.
