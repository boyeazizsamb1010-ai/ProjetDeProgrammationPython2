"""Génération des rapports texte."""

import os

from .analyse import est_valide, notes_evaluees, resume_cours, resume_etudiants
from .chargement import charger_cours, charger_etudiants, charger_notes


def executer(dossier_donnees, dossier_sortie):
    # chargement
    etudiants = charger_etudiants(dossier_donnees)
    cours = charger_cours(dossier_donnees)
    notes = charger_notes(dossier_donnees)
    print("Chargement terminé :", len(etudiants), "étudiants,", len(cours), "cours")

    # indicateurs globaux
    evaluees = notes_evaluees(notes)
    moyenne_generale = evaluees["note_finale"].mean()
    nb_valides = 0
    for note in evaluees["note_finale"]:
        if est_valide(note):
            nb_valides += 1
    taux = 100 * nb_valides / len(evaluees)
    print("Moyenne générale :", round(moyenne_generale, 2))
    print("Taux de réussite :", round(taux, 2), "%")

    # rapport global
    os.makedirs(dossier_sortie, exist_ok=True)
    texte = "RAPPORT GLOBAL\n==============\n"
    texte += "Étudiants           : " + str(len(etudiants)) + "\n"
    texte += "Cours               : " + str(len(cours)) + "\n"
    texte += "Notes enregistrées  : " + str(len(notes)) + "\n"
    texte += "Notes évaluées      : " + str(len(evaluees)) + "\n"
    texte += "Moyenne générale    : " + format(moyenne_generale, ".2f") + "\n"
    texte += "Taux de réussite    : " + format(taux, ".2f") + " %\n"
    fichier = open(os.path.join(dossier_sortie, "rapport_global.txt"), "w", encoding="utf-8")
    fichier.write(texte)
    fichier.close()

    # rapports par cours
    os.makedirs(os.path.join(dossier_sortie, "cours"), exist_ok=True)
    table_resume = resume_cours(notes, cours)
    for _, ligne in table_resume.iterrows():
        texte = "RAPPORT DU COURS " + ligne["code_cours"] + "\n"
        texte += "Nom                 : " + ligne["nom_cours"] + "\n"
        texte += "Étudiants évalués   : " + str(int(ligne["nb_evalues"])) + "\n"
        if ligne["nb_evalues"] == 0:
            texte += "Moyenne             : n/a\n"
            texte += "Taux de réussite    : n/a %\n"
            texte += "Meilleure note      : n/a\n"
            texte += "Moins bonne note    : n/a\n"
        else:
            texte += "Moyenne             : " + format(ligne["moyenne"], ".2f") + "\n"
            texte += "Taux de réussite    : " + format(ligne["taux_reussite"], ".2f") + " %\n"
            texte += "Meilleure note      : " + format(ligne["meilleure"], ".2f") + "\n"
            texte += "Moins bonne note    : " + format(ligne["pire"], ".2f") + "\n"
        fichier = open(os.path.join(dossier_sortie, "cours", ligne["code_cours"] + ".txt"), "w", encoding="utf-8")
        fichier.write(texte)
        fichier.close()

    # rapports par étudiant
    os.makedirs(os.path.join(dossier_sortie, "etudiants"), exist_ok=True)
    table_resume = resume_etudiants(notes, etudiants, cours)
    for _, ligne in table_resume.iterrows():
        texte = "RAPPORT DE " + ligne["nom_complet"] + "\n"
        texte += "Matricule           : " + ligne["matricule"] + "\n"
        texte += "Cohorte             : " + ligne["cohorte"] + "\n"
        texte += "Cours évalués       : " + str(int(ligne["nb_cours"])) + "\n"
        texte += "Cours validés       : " + str(int(ligne["nb_valides"])) + "\n"
        if ligne["nb_cours"] == 0:
            texte += "Moyenne générale    : n/a\n"
        else:
            texte += "Moyenne générale    : " + format(ligne["moyenne"], ".2f") + "\n"
        fichier = open(os.path.join(dossier_sortie, "etudiants", ligne["matricule"] + ".txt"), "w", encoding="utf-8")
        fichier.write(texte)
        fichier.close()

    print("Rapports écrits dans", dossier_sortie)


def formater_rapport_cours(ligne):    

    texte = "RAPPORT DU COURS " + ligne["code_cours"] + "\n"
    texte += "Nom                 : " + ligne["nom_cours"] + "\n"
    texte += "Étudiants évalués   : " + str(int(ligne["nb_evalues"])) + "\n"
    if ligne["nb_evalues"] == 0:
        texte += "Moyenne             : n/a\n"
        texte += "Taux de réussite    : n/a %\n"
        texte += "Meilleure note      : n/a\n"
        texte += "Moins bonne note    : n/a\n"
    else:
        texte += "Moyenne             : " + format(ligne["moyenne"], ".2f") + "\n"
        texte += "Taux de réussite    : " + format(ligne["taux_reussite"], ".2f") + " %\n"
        texte += "Meilleure note      : " + format(ligne["meilleure"], ".2f") + "\n"
        texte += "Moins bonne note    : " + format(ligne["pire"], ".2f") + "\n"

    return texte


def formater_rapport_etudiant(ligne):

    texte = "RAPPORT DE " + ligne["nom_complet"] + "\n"
    texte += "Matricule           : " + ligne["matricule"] + "\n"
    texte += "Cohorte             : " + ligne["cohorte"] + "\n"
    texte += "Cours évalués       : " + str(int(ligne["nb_cours"])) + "\n"
    texte += "Cours validés       : " + str(int(ligne["nb_valides"])) + "\n"
    if ligne["nb_cours"] == 0:
        texte += "Moyenne générale    : n/a\n"
    else:
        texte += "Moyenne générale    : " + format(ligne["moyenne"], ".2f") + "\n"

    return texte
            