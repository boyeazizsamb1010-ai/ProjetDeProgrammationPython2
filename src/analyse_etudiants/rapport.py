"""Génération des rapports texte."""

import os

from .analyse import est_valide, notes_evaluees, resume_cours, resume_etudiants, resume_global
from .chargement import charger_cours, charger_etudiants, charger_notes


def executer(dossier_donnees, dossier_sortie):
    # chargement
    etudiants = charger_etudiants(dossier_donnees)
    cours = charger_cours(dossier_donnees)
    notes = charger_notes(dossier_donnees)
    print("Chargement terminé :", len(etudiants), "étudiants,", len(cours), "cours")

    # indicateurs globaux
    resume = resume_global(notes, etudiants, cours)
    print("Moyenne générale :", round(resume["moyenne"], 2))
    print("Taux de réussite :", round(resume["taux_reussite"], 2), "%")

    # rapport global
    texte = formater_rapport_global(resume)
    ecrire_texte(os.path.join(dossier_sortie, "rapport_global.txt"), texte)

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
            

def formater_rapport_global(resume):
    texte = "RAPPORT GLOBAL\n==============\n"
    texte += "Étudiants           : " + str(resume["nb_etudiants"]) + "\n"
    texte += "Cours               : " + str(resume["nb_cours"]) + "\n"
    texte += "Notes enregistrées  : " + str(resume["nb_notes"]) + "\n"
    texte += "Notes évaluées      : " + str(resume["nb_evalues"]) + "\n"
    texte += "Moyenne générale    : " + format(resume["moyenne"], ".2f") + "\n"
    texte += "Taux de réussite    : " + format(resume["taux_reussite"], ".2f") + " %\n"
    return texte

def ecrire_texte(chemin, texte):
    # crée le dossier qui contient le fichier s'il n'existe pas encore
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    # with ferme le fichier tout seul, même en cas d'erreur
    with open(chemin, "w", encoding="utf-8") as fichier:
        fichier.write(texte)

# def generer_rapports(etudiants, cours, notes, dossier_sortie):
#     # 1. rapport global
#     resume = resume_global(notes, etudiants, cours)
#     ecrire_texte(os.path.join(dossier_sortie, "rapport_global.txt"), formater_rapport_global(resume))

#     # 2. un rapport par cours
#     table_cours = resume_cours(notes, cours)
#     for _, ligne in table_cours.iterrows():
#         chemin = os.path.join(dossier_sortie, "cours", ligne["code_cours"] + ".txt")
#         ecrire_texte(chemin, formater_rapport_cours(ligne))

#     # 3. un rapport par étudiant
#     table_etudiants = resume_etudiants(notes, etudiants, cours)
#     for _, ligne in table_etudiants.iterrows():
#         chemin = os.path.join(dossier_sortie, "etudiants", ligne["matricule"] + ".txt")
#         ecrire_texte(chemin, formater_rapport_etudiant(ligne))

#     # 4. combien de fichiers ont été écrits
#     return {"global": 1, "cours": len(table_cours), "etudiants": len(table_etudiants)}

