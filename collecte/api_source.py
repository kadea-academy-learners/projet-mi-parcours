"""Collecte depuis une API (module 7).

Avant d'écrire une ligne : lis les conditions d'utilisation de l'API, et note dans
docs/fiche_donnees.md l'URL, la licence, la date de collecte et l'autorisation.
Les clés et noms d'application se lisent dans le .env, jamais dans le code.
"""

import os

from dotenv import load_dotenv

load_dotenv()


def collecter():
    """Interroge l'API et enregistre la réponse brute dans data/brut/."""
    # À FAIRE (module 7) : requests.get(..., timeout=...), gestion des erreurs, cache local
    raise NotImplementedError
