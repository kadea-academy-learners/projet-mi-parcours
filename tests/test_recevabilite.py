"""Conditions de recevabilité du brief : sans elles, le projet n'est pas corrigé."""

import subprocess
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parent.parent


def fichiers_versionnes():
    try:
        sortie = subprocess.run(
            ["git", "ls-files"], cwd=RACINE, capture_output=True, text=True, check=True
        ).stdout
    except (OSError, subprocess.CalledProcessError):
        pytest.skip("pas de dépôt Git ici")
    return [Path(ligne) for ligne in sortie.splitlines()]


def test_env_example_present():
    assert (RACINE / ".env.example").exists()


def test_env_jamais_versionne():
    assert Path(".env") not in fichiers_versionnes(), "Le fichier .env est versionné : retire-le (git rm --cached .env)"


def test_aucune_base_versionnee():
    bases = [f for f in fichiers_versionnes() if f.suffix in {".db", ".sqlite", ".sqlite3"}]
    assert not bases, f"Base de données versionnée : {bases}"


def test_aucune_donnee_brute_versionnee():
    brutes = [f for f in fichiers_versionnes() if f.parts[:2] == ("data", "brut") and f.name != ".gitkeep"]
    assert not brutes, f"Données brutes versionnées : {brutes}"
