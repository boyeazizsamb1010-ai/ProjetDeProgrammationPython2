"""Tests de meilleurs_etudiants et de son affichage dans le rapport par cours (jalon 5).

Les petites tables sont faites à la main pour connaître le résultat attendu.
Les tests qui lisent donnees/ se lancent depuis la racine du dépôt.
"""

import pandas as pd
import pytest

from analyse_etudiants import meilleurs_etudiants
from analyse_etudiants.chargement import charger_cours, charger_etudiants, charger_notes
from analyse_etudiants.rapport import formater_rapport_cours


def petites_tables():
    """4 étudiants, 2 cours ; le cours 2 n'a aucune note."""
    etudiants = pd.DataFrame({
        "id_etudiant": [1, 2, 3, 4],
        "matricule": ["M1", "M2", "M3", "M4"],
        "prenom": ["Awa", "Modou", "Fatou", "Ibou"],
        "nom": ["Diop", "Fall", "Sarr", "Ba"],
    })
    cours = pd.DataFrame({"id_cours": [1, 2], "code_cours": ["C1", "C2"]})
    notes = pd.DataFrame({
        "id_etudiant": [1, 2, 3, 4],
        "id_cours": [1, 1, 1, 1],
        # M4 est absent (note vide), M1 et M3 sont à égalité
        "note_finale": [12.0, 15.5, 12.0, None],
    })
    return notes, etudiants, cours


def vraies_tables():
    dossier = "donnees"
    return charger_notes(dossier), charger_etudiants(dossier), charger_cours(dossier)


# ---------- le classement ----------

def test_colonnes_et_ordre():
    notes, etudiants, cours = petites_tables()
    table = meilleurs_etudiants(notes, etudiants, cours, 1)
    assert list(table.columns) == ["matricule", "nom_complet", "note_finale"]
    assert list(table["matricule"]) == ["M2", "M1", "M3"]
    assert list(table["note_finale"]) == [15.5, 12.0, 12.0]
    assert table.loc[0, "nom_complet"] == "Modou Fall"


def test_nombre_limite_le_resultat():
    notes, etudiants, cours = petites_tables()
    table = meilleurs_etudiants(notes, etudiants, cours, 1, nombre=1)
    assert list(table["matricule"]) == ["M2"]


def test_nombre_plus_grand_que_les_evalues():
    notes, etudiants, cours = petites_tables()
    table = meilleurs_etudiants(notes, etudiants, cours, 1, nombre=10)
    assert len(table) == 3          # seulement 3 étudiants évalués


def test_absent_ignore():
    notes, etudiants, cours = petites_tables()
    table = meilleurs_etudiants(notes, etudiants, cours, 1, nombre=10)
    assert "M4" not in list(table["matricule"])


def test_egalite_rangee_par_matricule():
    notes, etudiants, cours = petites_tables()
    table = meilleurs_etudiants(notes, etudiants, cours, 1, nombre=2)
    # M1 et M3 ont 12 : M1 passe avant M3
    assert list(table["matricule"]) == ["M2", "M1"]


def test_cours_sans_note_table_vide():
    notes, etudiants, cours = petites_tables()
    table = meilleurs_etudiants(notes, etudiants, cours, 2)
    assert len(table) == 0
    assert list(table.columns) == ["matricule", "nom_complet", "note_finale"]


def test_vraies_donnees_alg201():
    notes, etudiants, cours = vraies_tables()
    table = meilleurs_etudiants(notes, etudiants, cours, 1)   # ALG201, 3 par défaut
    assert list(table["matricule"]) == ["M26138", "M26109", "M26139"]
    assert list(table["note_finale"]) == pytest.approx([18.1, 16.4, 16.1])


def test_vraies_donnees_opt201_vide():
    notes, etudiants, cours = vraies_tables()
    id_opt201 = cours.loc[cours["code_cours"] == "OPT201", "id_cours"].iloc[0]
    assert len(meilleurs_etudiants(notes, etudiants, cours, id_opt201)) == 0


# ---------- les entrées refusées ----------

def test_cours_inexistant():
    notes, etudiants, cours = petites_tables()
    with pytest.raises(ValueError):
        meilleurs_etudiants(notes, etudiants, cours, 99)


@pytest.mark.parametrize("nombre", [0, -1])
def test_nombre_negatif_ou_nul(nombre):
    notes, etudiants, cours = petites_tables()
    with pytest.raises(ValueError):
        meilleurs_etudiants(notes, etudiants, cours, 1, nombre=nombre)


@pytest.mark.parametrize("nombre", [2.5, "3", True])
def test_nombre_pas_entier(nombre):
    notes, etudiants, cours = petites_tables()
    with pytest.raises(TypeError):
        meilleurs_etudiants(notes, etudiants, cours, 1, nombre=nombre)


# ---------- l'affichage dans le rapport par cours ----------

def ligne_cours(nb_evalues):
    return pd.Series({
        "code_cours": "C1", "nom_cours": "Cours test", "nb_evalues": nb_evalues,
        "moyenne": 13.0, "taux_reussite": 100.0, "meilleure": 15.5, "pire": 12.0,
    })


def test_rapport_cours_affiche_les_meilleurs():
    notes, etudiants, cours = petites_tables()
    meilleurs = meilleurs_etudiants(notes, etudiants, cours, 1, nombre=2)
    texte = formater_rapport_cours(ligne_cours(3), meilleurs)
    assert "Meilleurs étudiants :\n" in texte
    assert texte.endswith("  1. M2  Modou Fall : 15.50\n  2. M1  Awa Diop : 12.00\n")


def test_rapport_cours_sans_note():
    vide = pd.DataFrame(columns=["matricule", "nom_complet", "note_finale"])
    texte = formater_rapport_cours(ligne_cours(0), vide)
    assert texte.endswith("Meilleurs étudiants : n/a\n")


def test_rapport_cours_sans_partie_meilleurs():
    texte = formater_rapport_cours(ligne_cours(3))
    assert "Meilleurs" not in texte
