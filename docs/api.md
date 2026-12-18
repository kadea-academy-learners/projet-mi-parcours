# Documentation de l'API

> Une page, à tenir exacte : le correcteur compare chaque ligne aux réponses réelles.

Base : `http://localhost:5000/api`

| Méthode | Route | Accès | Paramètres | Codes possibles |
| --- | --- | --- | --- | --- |
| GET | `/api/sante` | public | aucun | 200 |
|  |  |  |  |  |

## Authentification

Comment obtenir un jeton, comment l'envoyer (en-tête), sa durée de validité, comment le révoquer.

## Exemples

### GET /api/sante

```bash
curl http://localhost:5000/api/sante
```

```json
{"statut": "ok"}
```

### À FAIRE : un exemple de requête et de réponse pour chaque route de ta fiche
