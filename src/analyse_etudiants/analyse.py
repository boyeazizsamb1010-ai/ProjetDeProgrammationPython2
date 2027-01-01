"""Calculs sur les notes des étudiants.

Ce module calcule la note finale d'un cours, dit si une note valide le cours,
calcule les taux de réussite et construit les tables de résumé utilisées par
les rapports (global, par cours, par étudiant).
"""

import pandas as pd
from numbers import Real
import numpy as np

SEUIL_VALIDATION = 10.0


def calculer_note_finale(controle_continu: float, examen: float) -> float:
    """Calcule la note finale d'un cours.

    La note finale vaut 40 % du contrôle continu plus 60 % de l'examen,
    arrondie à deux décimales.

    Args:
        controle_continu: Note de contrôle continu, entre 0 et 20.
        examen: Note d'examen, entre 0 et 20.

    Returns:
        La note finale, arrondie à deux décimales.
    
    Raises:
        TypeError: Si une des deux notes n'est pas un nombre (par exemple la
            chaîne "12" ou un booléen).
        ValueError: Si une des deux notes est hors de l'intervalle 0 à 20.
    """
    for nom, note in (("controle_continu", controle_continu), ("examen", examen)):
        if isinstance(note, bool) or not isinstance(note, Real):
            raise TypeError(
                f"{nom} doit être un nombre, pas {type(note).__name__} ({note!r})"
            )
        if not 0 <= note <= 20:
            raise ValueError(f"{nom} doit être compris entre 0 et 20, reçu {note}")
    return round(0.4 * controle_continu + 0.6 * examen, 2)


def est_valide(note: float) -> bool:
    """Indique si une note finale valide le cours.

    Args:
        note: Une note finale, entre 0 et 20.

    Returns:
        True si la note est d'au moins SEUIL_VALIDATION (10), donc valide
        le cours, False sinon.
    """
    return note >= SEUIL_VALIDATION


def taux_reussite(notes_finales: pd.Series) -> float:
    """Calcule le pourcentage de notes qui valident le cours.

    Args:
        notes_finales: Les notes finales évaluées, sans les absents.

    Returns:
        Le taux de réussite en pourcentage, entre 0 et 100.

    
    Raises:
        ValueError: Si la série est vide, car on ne peut pas diviser par zéro.        
    """
    if len(notes_finales) == 0:
        raise ValueError("taux_reussite : la série de notes est vide, taux impossible à calculer")
    valides = sum(est_valide(note) for note in notes_finales)
    return 100 * valides / len(notes_finales)


def notes_evaluees(notes: pd.DataFrame) -> pd.DataFrame:
    """Garde seulement les notes évaluées, sans les absents.

    Args:
        notes: La table des notes (notes.csv).

    Returns:
        Une copie filtrée de la table, sans les lignes dont la note finale est vide.
    """
    # dropna enlève les lignes dont la note finale est vide (les absents)
    return notes.dropna(subset=["note_finale"])


def resume_cours(notes: pd.DataFrame, cours: pd.DataFrame) -> pd.DataFrame:
    """Résume les résultats de chaque cours.

    Args:
        notes: La table des notes.
        cours: La table des cours.

    Returns:
        Une table avec une ligne par cours et les colonnes id_cours,
        code_cours, nom_cours, nb_evalues, moyenne, taux_reussite, meilleure
        et pire. Un cours sans note a nan dans les colonnes de calcul.
    """
    resultats = []
    evaluees = notes_evaluees(notes)
    # itertuples parcourt la table cours ligne par ligne
    for un_cours in cours.itertuples():
        # on garde les notes finales des lignes dont id_cours est celui du cours
        notes_finales = evaluees.loc[evaluees["id_cours"] == un_cours.id_cours, "note_finale"]
        # un cours sans note (OPT201) n'a ni moyenne ni meilleure note : on met nan (« pas un nombre »)
        a_des_notes = len(notes_finales) > 0
        resultats.append({
            "id_cours": un_cours.id_cours,
            "code_cours": un_cours.code_cours,
            "nom_cours": un_cours.nom_cours,
            "nb_evalues": len(notes_finales),
            "moyenne": notes_finales.mean() if a_des_notes else float("nan"),
            "taux_reussite": taux_reussite(notes_finales) if a_des_notes else float("nan"),
            "meilleure": notes_finales.max() if a_des_notes else float("nan"),
            "pire": notes_finales.min() if a_des_notes else float("nan"),
        })
    return pd.DataFrame(resultats)


def resume_etudiants(
    notes: pd.DataFrame, etudiants: pd.DataFrame, cours: pd.DataFrame
) -> pd.DataFrame:
    """Résume les résultats de chaque étudiant.

    Args:
        notes: La table des notes.
        etudiants: La table des étudiants.
        cours: La table des cours (gardée pour garder la même signature que
            les autres fonctions de résumé).

    Returns:
        Une table avec une ligne par étudiant et les colonnes id_etudiant,
        matricule, nom_complet, cohorte, nb_cours, nb_valides et moyenne.
        Un étudiant sans note a nan comme moyenne.
    """
    evaluees = notes_evaluees(notes)
    resultats = []
    for un_etudiant in etudiants.itertuples():
        # les lignes de notes de cet étudiant seulement
        siennes = evaluees[evaluees["id_etudiant"] == un_etudiant.id_etudiant]
        resultats.append({
            "id_etudiant": un_etudiant.id_etudiant,
            "matricule": un_etudiant.matricule,
            "nom_complet": f"{un_etudiant.prenom} {un_etudiant.nom}",
            "cohorte": un_etudiant.cohorte,
            "nb_cours": len(siennes),
            "nb_valides": int(sum(est_valide(s) for s in siennes["note_finale"])),
            "moyenne": siennes["note_finale"].mean() if len(siennes) else float("nan"),
        })
    return pd.DataFrame(resultats)


def resume_global(
    notes: pd.DataFrame, etudiants: pd.DataFrame, cours: pd.DataFrame
) -> dict[str, float]:
    """Calcule les indicateurs du rapport global.

    Args:
        notes: La table des notes.
        etudiants: La table des étudiants.
        cours: La table des cours.

    Returns:
        Un dictionnaire avec les clés nb_etudiants, nb_cours, nb_notes,
        nb_evalues, moyenne, mediane, ecart-type et taux_reussite.

    
    Raises:
        ValueError: Si aucune note n'est évaluée (taux impossible à calculer).        
    """
    # on enlève les absents : seules les notes évaluées comptent
    evaluees = notes_evaluees(notes)
    statistiques = resume_notes(evaluees["note_finale"])
    return {
        "nb_etudiants": len(etudiants),
        "nb_cours": len(cours),
        "nb_notes": len(notes),          # toutes les lignes, absents compris
        "nb_evalues": len(evaluees),     # sans les absents
        "moyenne": evaluees["note_finale"].mean(),
        "mediane": statistiques["mediane"],
        "ecart_type": statistiques["ecart_type"],
        "taux_reussite": taux_reussite(evaluees["note_finale"]),
    }


def resume_notes(notes_finales: pd.Series) -> dict[str, float]:
    """Calcule la moyenne, la médiane et l'écart-type des notes.

    Args:
        notes_finales: La colonne des notes finales ; les valeurs vides sont ignorées.
        
    Returns:
        Un dictionnaire avec la moyenne, la médiane et l'écart-type des notes.

    Raises:
        ValueError: Si la colonne ne contient aucune valeur.
    """
    valeurs = notes_finales.dropna() # retirer les valeurs vides
    if len(valeurs) == 0: 
        raise ValueError("La colonne de nombres est vide.")

    return {
        "moyenne": np.mean(valeurs),
        "mediane": np.median(valeurs),
        "ecart_type": np.std(valeurs, ddof=1),
    }

def meilleurs_etudiants(
    notes: pd.DataFrame,
    etudiants: pd.DataFrame,
    cours: pd.DataFrame,
    id_cours: int,
    nombre: int = 3,
) -> pd.DataFrame:
    """Donne les meilleurs étudiants d'un cours, du premier au dernier.

    Les absents (note finale vide) sont ignorés. À note égale, les étudiants
    sont rangés par matricule, pour que le classement soit toujours le même.

    Args:
        notes: La table des notes.
        etudiants: La table des étudiants.
        cours: La table des cours.
        id_cours: L'identifiant du cours (colonne id_cours de cours.csv).
        nombre: Le nombre d'étudiants à garder, 3 par défaut.

    Returns:
        Une table avec les colonnes matricule, nom_complet et note_finale,
        triée de la meilleure note à la moins bonne, avec au plus nombre
        lignes. Elle est vide pour un cours sans note comme OPT201.

    Raises:
        TypeError: Si nombre n'est pas un entier (par exemple 2.5, "3" ou True).
        ValueError: Si nombre est négatif ou nul, ou si le cours n'existe pas.
    """
    # un booléen est un int en Python : on le refuse à part
    if isinstance(nombre, bool) or not isinstance(nombre, (int, np.integer)):
        raise TypeError(
            f"nombre doit être un entier, pas {type(nombre).__name__} ({nombre!r})"
        )
    if nombre <= 0:
        raise ValueError(f"nombre doit être strictement positif, reçu {nombre}")
    if id_cours not in cours["id_cours"].values:
        raise ValueError(f"le cours {id_cours!r} n'existe pas dans la table des cours")

    evaluees = notes_evaluees(notes)
    du_cours = evaluees[evaluees["id_cours"] == id_cours]
    # merge ajoute à chaque note le matricule, le prénom et le nom de l'étudiant
    table = du_cours.merge(etudiants, on="id_etudiant")
    table["nom_complet"] = table["prenom"] + " " + table["nom"]
    # la meilleure note d'abord ; à égalité, l'ordre des matricules
    table = table.sort_values(["note_finale", "matricule"], ascending=[False, True])
    # head garde les nombre premières lignes ; reset_index renumérote 0, 1, 2...
    return table[["matricule", "nom_complet", "note_finale"]].head(nombre).reset_index(drop=True)