"""Pages publiques de l'application."""

from flask import Blueprint, render_template

bp = Blueprint("principal", __name__)


@bp.route("/")
def accueil():
    return render_template("index.html")


# À FAIRE : les pages de tes fonctionnalités (liste, fiche, recherche, tableau de bord...).
# Une page = une route + un gabarit qui hérite de base.html.
