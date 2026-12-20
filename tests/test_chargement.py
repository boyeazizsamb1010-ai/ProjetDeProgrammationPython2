import os

from analyse_etudiants.chargement import charger_cours, charger_etudiants, charger_notes


def ecrire(chemin, texte):
    with open(chemin, "w", encoding="utf-8") as fichier:
        fichier.write(texte)


def test_charger_etudiants_lit_les_lignes(tmp_path):
    ecrire(
        os.path.join(tmp_path, "etudiants.csv"),
        "id_etudiant,matricule,prenom,nom,genre,cohorte,email\n"
        "1,M1,Awa,Diop,F,L2-A,awa@x.sn\n",
    )
    etudiants = charger_etudiants(tmp_path)
    assert len(etudiants) == 1
    assert etudiants.loc[0, "nom"] == "Diop"


def test_charger_cours_lit_les_lignes(tmp_path):
    ecrire(
        os.path.join(tmp_path, "cours.csv"),
        "id_cours,code_cours,nom_cours,credits,semestre\n1,PY201,Python,4,S3\n",
    )
    assert charger_cours(tmp_path).loc[0, "code_cours"] == "PY201"


def test_charger_notes_garde_les_absents_vides(tmp_path):
    ecrire(
        os.path.join(tmp_path, "notes.csv"),
        "id_note,id_etudiant,id_cours,controle_continu,note_examen,note_finale,statut\n"
        "1,1,1,12,,,absent\n",
    )
    assert charger_notes(tmp_path)["note_finale"].isna().all()
