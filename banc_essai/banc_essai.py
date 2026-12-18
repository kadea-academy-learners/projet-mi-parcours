"""Banc d'essai de modèles (module 8) : python banc_essai/banc_essai.py

Installer d'abord les dépendances IA : pip install -r requirements-ia.txt

Exigences (critère 7) :
- au moins trois modèles du Hugging Face Hub, ceux de ta fiche sujet ;
- exactement le même protocole pour les trois : même jeu de test, mêmes réglages ;
- mesures de qualité, de temps et de mémoire sur ton matériel ;
- analyse de tokenisation sur tes propres textes (longueur, troncatures, mots locaux) ;
- résultats reproductibles, écrits dans banc_essai/resultats/.
"""

MODELES = [
    # À FAIRE : les identifiants exacts des modèles de ta fiche, par exemple "organisation/nom-du-modele"
]

JEU_DE_TEST = "banc_essai/jeu_test/jeu_test.csv"
GRAINE = 42  # même graine pour tous les modèles


def charger_jeu_de_test():
    # À FAIRE
    raise NotImplementedError


def analyser_tokenisation(modele, textes):
    # À FAIRE : nombre de tokens, textes tronqués, découpage des mots en lingala ou autres mots locaux
    raise NotImplementedError


def evaluer(modele, jeu):
    # À FAIRE : qualité, temps par exemple, mémoire maximale
    raise NotImplementedError


def main():
    # À FAIRE : boucle sur MODELES avec le même protocole, puis écriture des résultats
    raise NotImplementedError


if __name__ == "__main__":
    main()
