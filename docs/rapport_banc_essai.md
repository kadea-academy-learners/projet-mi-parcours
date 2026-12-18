# Rapport de banc d'essai (module 8)

## 1. Tâche et jeu de test

- Tâche : traduction fr → ln, orientation d'une demande, classement d'offres ou de signalements
- Jeu de test : taille, origine, qui l'a étiqueté, comment (voir `banc_essai/jeu_test/`)

## 2. Protocole commun

Réglages identiques pour les trois modèles : longueur maximale, troncature, graine, matériel utilisé
(processeur, mémoire, GPU ou non).

## 3. Modèles comparés

| Modèle (identifiant du Hub) | Licence | Usage commercial permis | Taille des poids |
| --- | --- | --- | --- |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

## 4. Analyse de tokenisation

| Modèle | Tokens moyens par texte | Textes tronqués | Exemple de mot local découpé |
| --- | --- | --- | --- |
|  |  |  |  |

## 5. Résultats

| Modèle | Qualité (métrique choisie) | Temps moyen par exemple | Mémoire maximale |
| --- | --- | --- | --- |
|  |  |  |  |

Pour les sujets de classement : matrice de confusion, et pour Quartier Signal le nombre d'urgences manquées.

## 6. Recommandation

Le modèle retenu, et pourquoi, chiffres à l'appui.

## 7. Limites

Ce que ce banc d'essai ne permet pas de conclure.

## 8. Reproduire

```bash
pip install -r requirements-ia.txt
python banc_essai/banc_essai.py
```
