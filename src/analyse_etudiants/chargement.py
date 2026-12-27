"""Chargement des fichiers CSV."""

import os
import pandas as pd

def charger_etudiants(dossier_donnees: str) -> pd.DataFrame: 
    """Charge le fichier etudiants.csv.
    
    Args:
        dossier_donnees: Le dossier qui contient le fichier etudiants.csv.

    Returns:
        Un tableau pandas qui contient les informations de chaque étudiant.

    Raises:
        FileNotFoundError: Si le fichier etudiants.csv est introuvable.
        ValueError: Si une colonne manque.
    """
    chemin = os.path.join(dossier_donnees, "etudiants.csv")                      
    if not os.path.exists(chemin):                           
        raise FileNotFoundError(f"Le fichier etudiants.csv est introuvable sur {chemin}")
    
    table = pd.read_csv(chemin)
    attendues = {"id_etudiant", "matricule", "prenom", "nom", "genre", "cohorte", "email"}        
    manquantes = attendues - set(table)                         
    if manquantes:
        raise ValueError(f"Colonnes manquantes dans etudiants.csv {manquantes}")

    return table


def charger_cours(dossier_donnees: str) -> pd.DataFrame:
    """Charge le fichier cours.csv.
    
    Args: 
        dossier_donnees: Le dossier qui contient le fichier cours.csv.

    Returns:
        Un tableau pandas qui contient les informations de chaque cours.
        
    Raises: 
        FileNotFoundError: Si le fichier cours.csv est introuvable.
        ValueError: Si une colonne manque.
    """
    chemin = os.path.join(dossier_donnees, "cours.csv")                      
    if not os.path.exists(chemin):                           
        raise FileNotFoundError(f"Le fichier cours.csv est introuvable sur {chemin}")
        
    table = pd.read_csv(chemin)
    attendues = {"id_cours", "code_cours", "nom_cours", "credits", "semestre"}        
    manquantes = attendues - set(table)                         
    if manquantes:
        raise ValueError(f"Colonnes manquantes dans cours.csv {manquantes}")
    
    return table

def charger_notes(dossier_donnees: str) -> pd.DataFrame:
    """Charge le fichier notes.csv.
    
    Args: 
        dossier_donnees: Le dossier qui contient le fichier notes.csv.
        
    Returns:
        Un tableau pandas qui contient les informations de chaque note.
        
    Raises: 
        FileNotFoundError: Si le fichier notes.csv est introuvable.
        ValueError: Si une colonne manque.
    """
    chemin = os.path.join(dossier_donnees, "notes.csv")                      
    if not os.path.exists(chemin):                           
        raise FileNotFoundError(f"Le fichier notes.csv est introuvable sur {chemin}")
            
    table = pd.read_csv(chemin)
    attendues = {"id_note", "id_etudiant", "id_cours", "controle_continu", "note_examen", "note_finale", "statut"}        
    manquantes = attendues - set(table)                         
    if manquantes:
        raise ValueError(f"Colonnes manquantes dans notes.csv {manquantes}")
    
    return table
