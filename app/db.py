"""Connexion à la base SQLite et création du schéma.

Toutes les requêtes doivent être paramétrées :
    db.execute("SELECT * FROM produit WHERE id = ?", (identifiant,))
Jamais de f-string ni de concaténation pour construire une requête.
"""

import sqlite3
from pathlib import Path

import click
from flask import current_app, g

DOSSIER_BASE = Path(__file__).resolve().parent.parent / "database"


def get_db():
    """Renvoie la connexion de la requête en cours (créée à la première demande)."""
    if "db" not in g:
        chemin = Path(current_app.instance_path) / current_app.config["DATABASE"]
        g.db = sqlite3.connect(chemin)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(e=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Rejoue schema.sql puis vues.sql : le script doit pouvoir être relancé sans erreur."""
    db = get_db()
    for fichier in ("schema.sql", "vues.sql"):
        db.executescript((DOSSIER_BASE / fichier).read_text(encoding="utf-8"))
    db.commit()


@click.command("init-db")
def init_db_command():
    """Crée (ou recrée) les tables et les vues."""
    init_db()
    click.echo("Base initialisée.")


def init_app(app):
    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db_command)
