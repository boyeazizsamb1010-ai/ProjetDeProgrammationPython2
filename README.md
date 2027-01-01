# analyse_etudiants

Package Python qui analyse les résultats des étudiants à partir de fichiers CSV et produit des rapports texte : un rapport global, un rapport par cours et un rapport par étudiant.

## Installation

Il faut Python 3.10 ou plus récent.

Pour installer le package depuis TestPyPI :

```bash
python -m pip install pandas numpy
python -m pip install --index-url https://test.pypi.org/simple/ --no-deps analyse-etudiants-samb-badji
```

Pour développer, à la racine du projet :

```bash
python -m pip install -e .
python -m pip install pytest
```
## Fonctionnalités

- Il charge les fichiers CSV et signale un fichier ou une colonne manquante.
- Il calcule la note finale et le taux de réussite.
- Il calcule la moyenne, la médiane et l'écart-type des notes.
- Il affiche les meilleurs étudiants de chaque cours.
- Il écrit les rapports dans des fichiers texte.


## Exemple d'utilisation

En Python, dans un dossier qui contient `donnees/` :

```python
from analyse_etudiants import executer

executer("donnees", "sorties")
```

En ligne de commande :

```bash
python -m analyse_etudiants.principal
```
