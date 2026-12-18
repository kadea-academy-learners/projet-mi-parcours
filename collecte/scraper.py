"""Scraping autorisé (module 7).

Conditions (critère 6) :
- lire robots.txt et les conditions d'utilisation du site ;
- obtenir un accord écrit en cas de doute (à mentionner dans la fiche de données) ;
- attendre au moins 2 secondes entre deux pages ;
- s'identifier avec un User-Agent honnête.
"""

PAUSE_ENTRE_PAGES = 2  # secondes, minimum exigé par le brief


def robots_autorise(url):
    """Renvoie True si robots.txt autorise la collecte de cette URL."""
    # À FAIRE (module 7) : urllib.robotparser
    raise NotImplementedError


def scraper():
    """Parcourt les pages autorisées et enregistre les données brutes dans data/brut/."""
    # À FAIRE (module 7) : requests + BeautifulSoup, time.sleep(PAUSE_ENTRE_PAGES) entre les pages
    raise NotImplementedError
