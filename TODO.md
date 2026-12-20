# TODO — analyse_etudiants

Cochez les cases au fur et à mesure.
Chaque point renvoie à un objectif du cours (OS). L'énoncé détaille les consignes.

## Jalon 0 — Organisation
- [ ] Dépôt GitHub créé (un seul par binôme, votre collègue ajouté comme collaborateur) et premier commit
- [ ] Environnement virtuel `.venv` créé et activé
- [ ] `python -m pip install -e .` puis `python -m pip install pandas pytest` (Pandas n'est pas encore déclaré dans `pyproject.toml` : vous le corrigerez au jalon 6)

## Jalon 1 — Lire et décomposer le code (OS1)
- [ ] Lancer `python -m analyse_etudiants.principal`, lire le rapport global, comparer avec l'énoncé
- [ ] Copier `sorties/` en `sorties_avant/` avant de toucher au code
- [ ] Lire `rapport.executer` : repérer charger / calculer / fabriquer le texte / écrire les fichiers
- [ ] Créer, une à la fois, en comparant les sorties après chacune : `resume_global` (dans `analyse.py`), `formater_rapport_global`, `formater_rapport_cours`, `formater_rapport_etudiant`, `ecrire_texte`, `generer_rapports` (dans `rapport.py`)
- [ ] `executer` ne fait plus que : charger, appeler `generer_rapports`, afficher un message
- [ ] `sorties/` contient exactement les mêmes fichiers que `sorties_avant/`

## Jalon 2 — Structure du package (OS2)
- [ ] `__init__.py` est vide : décidez de l'API publique et complétez-le
- [ ] `demo.py` doit tourner depuis un autre dossier une fois le package installé

## Jalon 3 — Qualité du code (OS3)
- [ ] Docstrings (style Google) sur tout ce qui est public
- [ ] Annotations de types sur les fonctions et méthodes
- [ ] Validation des entrées : choisissez `TypeError` ou `ValueError` et justifiez-le
- [ ] Fichier ou colonne manquants : message d'erreur clair, sans plantage brutal

## Jalon 4 — Tests (OS4)
- [ ] Tests de `calculer_note_finale`, `est_valide`, `taux_reussite` : cas normaux, cas limites (10 exactement), erreurs attendues
- [ ] Tests du cours sans note (OPT201) et de l'étudiant sans note (M26140)
- [ ] Un test compare le taux de réussite calculé à la colonne `statut` de `notes.csv`
- [ ] Un test échoue à cause d'un défaut du code : trouvez-le et corrigez-le

## Jalon 5 — Nouvelles fonctions
- [ ] `resume_notes` avec NumPy (moyenne, médiane, écart-type), testée et ajoutée au rapport global
- [ ] `meilleurs_etudiants` (voir l'énoncé), testée, documentée et ajoutée au rapport par cours

## Jalon 6 — Métadonnées (OS5)
- [ ] `pyproject.toml` complet (nom unique, version, description, Python minimal, dépendances, extras)
- [ ] README complet

## Jalon 7 — Publication (OS6)
- [ ] `pytest` entièrement vert, `dist/` vidé, `python -m build`, `twine check`
- [ ] Publication sur TestPyPI
- [ ] Validation dans un environnement vierge, dans un dossier hors du projet
- [ ] Compte rendu rempli
