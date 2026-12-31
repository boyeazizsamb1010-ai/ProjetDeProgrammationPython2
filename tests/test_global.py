import pandas as pd

from analyse_etudiants.analyse import resume_global
from analyse_etudiants.chargement import charger_cours, charger_etudiants, charger_notes
from analyse_etudiants.rapport import formater_rapport_global


def petites_tables():
    etudiants = pd.DataFrame({"id_etudiant": [1, 2]})
    cours = pd.DataFrame({"id_cours": [1]})
    # 3 notes : 12 (admis), 8 (ajourné) et un absent (note vide)
    notes = pd.DataFrame({"note_finale": [12.0, 8.0, None]})
    return notes, etudiants, cours


def test_resume_global_compte_et_calcule():
    notes, etudiants, cours = petites_tables()
    resume = resume_global(notes, etudiants, cours)
    assert resume["nb_etudiants"] == 2
    assert resume["nb_cours"] == 1
    assert resume["nb_notes"] == 3
    assert resume["nb_evalues"] == 2          # l'absent n'est pas compté
    assert resume["moyenne"] == 10.0          # (12 + 8) / 2
    assert resume["taux_reussite"] == 50.0    # 1 admis sur 2 évalués


def test_resume_global_sur_les_vraies_donnees():
    resume = resume_global(
        charger_notes("donnees"), charger_etudiants("donnees"), charger_cours("donnees")
    )
    assert (resume["nb_etudiants"], resume["nb_cours"], resume["nb_notes"]) == (40, 7, 196)
    assert resume["nb_evalues"] == 193
    assert round(resume["moyenne"], 2) == 10.87


def test_formater_rapport_global():
    resume = {"nb_etudiants": 2, "nb_cours": 1, "nb_notes": 3,
              "nb_evalues": 2, "moyenne": 10.0,"mediane": 10.0, "ecart_type": 2.0, "taux_reussite": 50.0}
    texte = formater_rapport_global(resume)
    assert texte.startswith("RAPPORT GLOBAL\n")
    assert "Notes évaluées      : 2\n" in texte
    assert "Moyenne générale    : 10.00\n" in texte
    assert "Médiane générale    : 10.00\n" in texte
    assert "Ecart-type générale : 2.00\n" in texte
    assert texte.endswith("Taux de réussite    : 50.00 %\n")
