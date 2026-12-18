"""Vérifications de base : l'application démarre depuis un clone neuf.

Ces tests passent dès le départ. Garde-les verts à chaque commit,
et ajoute à côté les tests de tes propres fonctionnalités.
"""

from app.db import get_db, init_db


def test_accueil_repond(client):
    assert client.get("/").status_code == 200


def test_api_sante(client):
    reponse = client.get("/api/sante")
    assert reponse.status_code == 200
    assert reponse.is_json


def test_page_404_propre(client):
    reponse = client.get("/page-qui-n-existe-pas")
    assert reponse.status_code == 404
    assert b"Traceback" not in reponse.data


def test_schema_rejouable(app):
    """Le script de création se relance sans erreur (critère 5)."""
    with app.app_context():
        init_db()
        init_db()
        tables = get_db().execute("SELECT name FROM sqlite_master WHERE type = 'table'").fetchall()
    assert tables
