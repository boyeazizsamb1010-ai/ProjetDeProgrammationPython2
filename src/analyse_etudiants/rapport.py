"""Génération des rapports texte."""

import os
import pandas as pd

from .analyse import meilleurs_etudiants, resume_cours, resume_etudiants, resume_global
from .chargement import charger_cours, charger_etudiants, charger_notes

def executer(dossier_donnees: str, dossier_sortie: str) -> None:
    """Charge les données puis écrit les rapports.

    Args:
        dossier_donnees: Le dossier qui contient les fichiers CSV.
        dossier_sortie: Le dossier qui contient les rapports texte.

    Raises:
        FileNotFoundError: Si un des fichiers CSV est introuvable.
        ValueError: Si une colonne manque.
    """
    etudiants = charger_etudiants(dossier_donnees)
    cours = charger_cours(dossier_donnees)
    notes = charger_notes(dossier_donnees)
    nombres = generer_rapports(etudiants, cours, notes, dossier_sortie)
    print("Rapports écrits dans", dossier_sortie, ":", nombres)


def formater_rapport_cours(ligne: pd.Series, meilleurs: pd.DataFrame | None = None) -> str:
    """Formate l'affichage du rapport d'un cours.
        
    Args:
        ligne: Une ligne du tableau pandas qui contient les informations d'un cours.
        meilleurs: Les meilleurs étudiants du cours, comme les donne
            meilleurs_etudiants. S'il vaut None, le rapport n'a pas cette partie.
    
    Returns:
        Le texte du rapport d'un cours.
    """  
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

    # les meilleurs étudiants, sous les statistiques
    if meilleurs is not None:
        if len(meilleurs) == 0:
            texte += "Meilleurs étudiants : n/a\n"
        else:
            texte += "Meilleurs étudiants :\n"
            # enumerate numérote les lignes à partir de 1
            for rang, etudiant in enumerate(meilleurs.itertuples(), start=1):
                texte += (f"  {rang}. {etudiant.matricule}  {etudiant.nom_complet}"
                          f" : {etudiant.note_finale:.2f}\n")

    return texte

def formater_rapport_etudiant(ligne: pd.Series) -> str:
    """Formate le texte du rapport d'un étudiant.

    Args:
        ligne: Une ligne du tableau pandas qui contient les informations d'un étudiant.
        
    Returns:
        Le texte du rapport d'un étudiant.
    """  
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
            
def formater_rapport_global(resume: dict) -> str:
    """Formate l'affichage du rapport global.
            
    Args:
        resume: Un dictionnaire qui contient les chiffres globaux.
        
    Returns:
        Le texte du rapport global.
    """  
    texte = "RAPPORT GLOBAL\n==============\n"
    texte += "Étudiants           : " + str(resume["nb_etudiants"]) + "\n"
    texte += "Cours               : " + str(resume["nb_cours"]) + "\n"
    texte += "Notes enregistrées  : " + str(resume["nb_notes"]) + "\n"
    texte += "Notes évaluées      : " + str(resume["nb_evalues"]) + "\n"
    texte += "Moyenne générale    : " + format(resume["moyenne"], ".2f") + "\n"
    texte += "Médiane générale    : " + format(resume["mediane"], ".2f") + "\n"
    texte += "Écart-type          : " + format(resume["ecart_type"], ".2f") + "\n"
    texte += "Taux de réussite    : " + format(resume["taux_reussite"], ".2f") + " %\n"
    return texte

def ecrire_texte(chemin: str, texte: str) -> None:
    """Écrit le texte dans un fichier, en créant le dossier si besoin.

    Args:
        chemin: Le chemin du fichier à écrire.
        texte: Le contenu à écrire dans le fichier.
    """
    # crée le dossier qui contient le fichier s'il n'existe pas encore
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    # with ferme le fichier tout seul, même en cas d'erreur
    with open(chemin, "w", encoding="utf-8") as fichier:
        fichier.write(texte)

def generer_rapports(etudiants:pd.DataFrame, cours:pd.DataFrame, notes:pd.DataFrame, dossier_sortie: str) -> dict[str, int]:
    """Génère tous les rapports : global, par cours et par étudiant.
                
    Args:
        etudiants: Le tableau pandas qui contient les informations des étudiants.
        cours: Le tableau pandas qui contient les informations des cours.
        notes: Le tableau pandas qui contient les informations des notes.
        dossier_sortie: Le dossier qui contient les rapports texte.

    Returns:
        Le nombre de fichiers écrits par catégorie : global, cours et étudiants.
    """  
    # 1. rapport global
    resume = resume_global(notes, etudiants, cours)
    ecrire_texte(os.path.join(dossier_sortie, "rapport_global.txt"), formater_rapport_global(resume))

    # 2. un rapport par cours
    table_cours = resume_cours(notes, cours)
    for _, ligne in table_cours.iterrows():
        chemin = os.path.join(dossier_sortie, "cours", ligne["code_cours"] + ".txt")
        meilleurs = meilleurs_etudiants(notes, etudiants, cours, ligne["id_cours"])
        ecrire_texte(chemin, formater_rapport_cours(ligne, meilleurs))

    # 3. un rapport par étudiant
    table_etudiants = resume_etudiants(notes, etudiants, cours)
    for _, ligne in table_etudiants.iterrows():
        chemin = os.path.join(dossier_sortie, "etudiants", ligne["matricule"] + ".txt")
        ecrire_texte(chemin, formater_rapport_etudiant(ligne))

    # 4. combien de fichiers ont été écrits
    return {"global": 1, "cours": len(table_cours), "etudiants": len(table_etudiants)}