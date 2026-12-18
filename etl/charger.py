"""ETL, étape 3 : charger les lignes valides dans la base.

Le chargement doit être rejouable : relancer l'ETL ne crée aucun doublon
(contrainte d'unicité dans le schéma + INSERT ... ON CONFLICT DO NOTHING, par exemple).
Requêtes paramétrées uniquement.
"""


def charger(connexion, lignes_valides):
    """Insère les lignes et renvoie le nombre de lignes réellement ajoutées."""
    # À FAIRE (module 5)
    raise NotImplementedError
