# NOM DU PROJET

> **À compléter.** Ce README est un gabarit : remplace chaque passage entre crochets ou marqué « À FAIRE ».
> Le correcteur clone ton dépôt dans un dossier neuf et suit ce fichier à la lettre :
> ce qui ne se lance pas en le suivant est noté comme ne fonctionnant pas.

[Une phrase : quel service ton application rend, et à quel client.]

- **Sujet de départ** : [SokoPrix, SantéProche, EmploiJeunes, Quartier Signal ou AgriConseil]
- **Client** : [nom et activité, avec son accord]
- **Démo (5 minutes)** : [lien]

## Captures d'écran

[À FAIRE : deux ou trois captures, dont une à 375 px de large.]

## Fonctionnalités

Coche celles qui fonctionnent du début à la fin, cas d'erreur compris.

- [ ] 1. [fonctionnalité de ta fiche]
- [ ] 2.
- [ ] 3.
- [ ] 4.
- [ ] 5.
- [ ] 6.
- [ ] 7.
- [ ] 8.
- [ ] 9.
- [ ] 10. [fonctionnalité qui s'appuie sur le modèle retenu au banc d'essai]

## Installer et lancer

```bash
git clone <url-de-ton-depot>
cd <ton-depot>
python -m venv .venv
source .venv/bin/activate          # Windows : .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # puis remplis SECRET_KEY (voir le commentaire dans le fichier)
flask --app app init-db            # crée la base (rejouable)
flask --app app creer-admin        # crée le compte administrateur (aucun compte par défaut)
flask --app app run --debug
```

Puis ouvre http://localhost:5000.

### Pipeline ETL

```bash
python -m etl.pipeline data/[fichier_source]
```

[À FAIRE : où trouver le journal et le fichier des rejets.]

### Carnet de nettoyage

```bash
jupyter notebook notebooks/carnet_nettoyage.ipynb
```

### Banc d'essai

```bash
pip install -r requirements-ia.txt
python banc_essai/banc_essai.py
```

### Tests

```bash
python -m pytest
```

## Organisation du dépôt

| Dossier ou fichier | Contenu | Module |
| --- | --- | --- |
| `app/` | Application Flask : routes, gabarits Jinja2, styles | 1 à 6 |
| `app/routes/api.py` | API REST en JSON | 6 |
| `app/routes/auth.py` | Comptes, connexion, droits | 6 |
| `database/` | `schema.sql` et `vues.sql`, rejouables | 5 |
| `etl/` | Extraction, transformation, chargement, séparés | 5 |
| `collecte/` | Appel d'API et scraping autorisé | 7 |
| `notebooks/` | Carnet de nettoyage rejouable | 7 |
| `banc_essai/` | Script, jeu de test et résultats du banc d'essai | 8 |
| `data/` | `fictif/` (versionné), `brut/`, `propre/`, `rejets/` (non versionnés) | 5 à 7 |
| `docs/` | Fiche de données, documentation de l'API, rapport de banc d'essai | 6 à 8 |
| `tests/` | Tests de démarrage et de recevabilité, et les tiens | tous |

Les commentaires `À FAIRE` dans le code indiquent où intervenir et à quel module.

## Documentation

- [Fiche de données](docs/fiche_donnees.md)
- [Documentation de l'API](docs/api.md)
- [Rapport de banc d'essai](docs/rapport_banc_essai.md)

## Vérification automatique

À chaque `git push`, GitHub Actions lance les tests et affiche, dans l'onglet **Actions** >
dernière exécution > **Summary**, le nombre de commits, de branches fusionnées et la présence de la licence.
Ce n'est pas la note : le projet est évalué par le coach avec le barème du brief.

## Avant le premier commit

- [ ] Remplacer « NOM DU PROJET » ici et dans `app/templates/base.html`.
- [ ] Ajouter une licence (fichier `LICENSE`, voir https://choosealicense.com/).
- [ ] Vérifier que `.env` n'apparaît pas dans `git status`.

## Licence

[À FAIRE : nom de la licence choisie.]
