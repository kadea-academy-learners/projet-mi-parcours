"""API REST en JSON, sous le préfixe /api.

Les routes à réaliser sont celles de ta fiche sujet (voir le brief).
Codes attendus : 200, 201, 400, 401, 403, 404.
Chaque route est décrite dans docs/api.md.
"""

from flask import Blueprint, jsonify

bp = Blueprint("api", __name__, url_prefix="/api")


@bp.get("/sante")
def sante():
    """Route de vérification : l'API répond. Tu peux la garder telle quelle."""
    return jsonify({"statut": "ok"})


# À FAIRE (module 6) : les routes de ta fiche, par exemple
#   GET  /api/<ressources>        liste filtrée (public)
#   GET  /api/<ressources>/<id>   détail, 404 si l'identifiant n'existe pas
#   POST /api/<ressources>        écriture protégée par jeton (400, 401, 403)
