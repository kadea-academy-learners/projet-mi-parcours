"""Configuration de l'application, lue depuis le fichier .env."""

import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY")
    DATABASE = os.environ.get("DATABASE", "projet.db")

    # À FAIRE (module 6, sécurité) : régler les cookies de session.
    # Le brief demande un cookie HttpOnly et SameSite=Lax.
    # Doc : https://flask.palletsprojects.com/en/stable/config/#SESSION_COOKIE_HTTPONLY


class ConfigTest(Config):
    """Configuration utilisée par les tests : base temporaire, clé factice."""

    TESTING = True
    SECRET_KEY = "cle-de-test"
    WTF_CSRF_ENABLED = False
