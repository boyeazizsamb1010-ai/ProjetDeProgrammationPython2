"""Tests des calculs de base d'analyse.py (jalon 4).

On teste calculer_note_finale, est_valide et taux_reussite : cas normaux,
cas limites (notes 0 et 20, note finale exactement égale à 10) et erreurs
attendues. Les tests qui lisent donnees/ se lancent depuis la racine du
dépôt, comme les autres tests du projet.
"""

import pandas as pd
import pytest

from analyse_etudiants.analyse import calculer_note_finale, est_valide, taux_reussite
from analyse_etudiants.chargement import charger_notes


# ---------- calculer_note_finale ----------

@pytest.mark.parametrize(
    "controle_continu, examen, attendu",
    [
        (12, 14, 13.2),        # 0,4 x 12 + 0,6 x 14 = 4,8 + 8,4
        (7.0, 3.75, 5.05),     # 2,8 + 2,25 (1re ligne de notes.csv)
        (9.75, 11.25, 10.65),  # 3,9 + 6,75
        (13, 13.33, 13.2),     # 5,2 + 7,998 = 13,198, arrondi à 13,2
    ],
)
def test_calculer_note_finale_cas_normaux(controle_continu, examen, attendu):
    assert calculer_note_finale(controle_continu, examen) == pytest.approx(attendu)


@pytest.mark.parametrize(
    "controle_continu, examen, attendu",
    [
        (0, 0, 0.0),     # notes minimales
        (20, 20, 20.0),  # notes maximales
        (0, 20, 12.0),   # 0,6 x 20
        (20, 0, 8.0),    # 0,4 x 20
        (10, 10, 10.0),  # note finale exactement égale au seuil
    ],
)
def test_calculer_note_finale_cas_limites(controle_continu, examen, attendu):
    assert calculer_note_finale(controle_continu, examen) == pytest.approx(attendu)


@pytest.mark.parametrize("controle_continu, examen", [(25, 12), (12, 25), (-1, 12), (12, 20.5)])
def test_calculer_note_finale_refuse_hors_intervalle(controle_continu, examen):
    with pytest.raises(ValueError, match="entre 0 et 20"):
        calculer_note_finale(controle_continu, examen)


@pytest.mark.parametrize("controle_continu, examen", [("12", 14), (12, None), (True, 14)])
def test_calculer_note_finale_refuse_pas_un_nombre(controle_continu, examen):
    with pytest.raises(TypeError, match="doit être un nombre"):
        calculer_note_finale(controle_continu, examen)


def test_calculer_note_finale_retrouve_les_notes_du_fichier():
    # pour chaque note évaluée de notes.csv, on recalcule la note finale
    evaluees = charger_notes("donnees").dropna(subset=["note_finale"])
    for ligne in evaluees.itertuples():
        calculee = calculer_note_finale(ligne.controle_continu, ligne.note_examen)
        assert calculee == pytest.approx(ligne.note_finale), f"note {ligne.id_note}"


# ---------- est_valide ----------

@pytest.mark.parametrize(
    "note, attendu",
    [
        (0, False),
        (9.99, False),
        (10, True),     # 10 pile : le cours est validé (règle de l'énoncé)
        (10.01, True),
        (20, True),
    ],
)
def test_est_valide(note, attendu):
    assert est_valide(note) is attendu


def test_est_valide_d_accord_avec_la_colonne_statut():
    # statut est le résultat officiel : admis si et seulement si est_valide
    evaluees = charger_notes("donnees").dropna(subset=["note_finale"])
    for ligne in evaluees.itertuples():
        assert est_valide(ligne.note_finale) == (ligne.statut == "admis"), (
            f"note {ligne.id_note} : {ligne.note_finale} est {ligne.statut}"
        )


# ---------- taux_reussite ----------

@pytest.mark.parametrize(
    "notes, attendu",
    [
        ([12, 8, 15, 6], 50.0),   # 2 admis sur 4
        ([12, 15, 20], 100.0),    # tous admis
        ([0, 5, 9.99], 0.0),      # aucun admis
        ([10, 9.99], 50.0),       # 10 pile compte comme admis
        ([10], 100.0),
    ],
)
def test_taux_reussite(notes, attendu):
    assert taux_reussite(pd.Series(notes, dtype=float)) == pytest.approx(attendu)


def test_taux_reussite_refuse_une_serie_vide():
    with pytest.raises(ValueError, match="vide"):
        taux_reussite(pd.Series([], dtype=float))
