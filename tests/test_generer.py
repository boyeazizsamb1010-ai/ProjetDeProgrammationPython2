import os

from analyse_etudiants.chargement import charger_cours, charger_etudiants, charger_notes
from analyse_etudiants.rapport import ecrire_texte, generer_rapports


def test_ecrire_texte_cree_les_dossiers(tmp_path):
    chemin = os.path.join(tmp_path, "a", "b", "essai.txt")
    ecrire_texte(chemin, "bonjour\n")
    with open(chemin, encoding="utf-8") as fichier:
        assert fichier.read() == "bonjour\n"


def test_generer_rapports_compte_les_fichiers(tmp_path):
    nombres = generer_rapports(
        charger_etudiants("donnees"), charger_cours("donnees"), charger_notes("donnees"), tmp_path
    )
    assert nombres == {"global": 1, "cours": 7, "etudiants": 40}
    assert len(os.listdir(os.path.join(tmp_path, "cours"))) == 7
    assert len(os.listdir(os.path.join(tmp_path, "etudiants"))) == 40
