"""Lance le pipeline complet : python -m etl.pipeline <fichier_source>

Attendu (critère 5) : trois étapes séparées, un journal dans logs/etl.log
(lignes lues, valides, rejetées, insérées) et un fichier des rejets dans data/rejets/.
"""

import logging
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent

logging.basicConfig(
    filename=RACINE / "logs" / "etl.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)
journal = logging.getLogger("etl")


def main(source):
    journal.info("Début du pipeline pour %s", source)
    # À FAIRE (module 5) : extraire -> transformer -> écrire les rejets -> charger -> journaliser le bilan
    raise NotImplementedError


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage : python -m etl.pipeline <fichier_source>")
    main(sys.argv[1])
