from analyse_etudiants import charger_cours, charger_notes, charger_etudiants, resume_cours, resume_etudiants, notes_evaluees, taux_reussite
import pandas as pd
import pytest

def test_cours_sans_note():
    
    dossier_donnees = "donnees"
    cours = charger_cours(dossier_donnees)
    notes = charger_notes(dossier_donnees)
    table = resume_cours(notes, cours)
    ligne = table[table["code_cours"] == "OPT201"].iloc[0]
    
    assert ligne["nb_evalues"] == 0
    assert pd.isna(ligne["moyenne"])


def test_etudiant_sans_note():

    dossier_donnees = "donnees"
    etudiants = charger_etudiants(dossier_donnees)
    cours = charger_cours(dossier_donnees)
    notes = charger_notes(dossier_donnees)
    table = resume_etudiants(notes, etudiants, cours)
    ligne = table[table["matricule"] == "M26140"].iloc[0]

    assert ligne["nb_cours"] == 0
    assert pd.isna(ligne["moyenne"])

def test_taux_reussite_conforme_au_statut():

    dossier_donnees = "donnees"
    notes = charger_notes(dossier_donnees)
    evaluees = notes_evaluees(notes)
    taux_calcule = taux_reussite(evaluees['note_finale'])

    nb_admis = (notes["statut"] == "admis").sum()
    nb_ajournes = (notes["statut"] == "ajourné").sum()
    taux_officiel = nb_admis / (nb_admis + nb_ajournes) * 100   

    assert taux_calcule == pytest.approx(taux_officiel)