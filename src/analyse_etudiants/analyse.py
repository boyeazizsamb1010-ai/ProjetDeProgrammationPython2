"""Calculs sur les notes."""

import pandas as pd

SEUIL_VALIDATION = 10.0


def calculer_note_finale(controle_continu, examen):
    return round(0.4 * controle_continu + 0.6 * examen, 2)


def est_valide(note):
    return note > SEUIL_VALIDATION


def taux_reussite(notes_finales):
    valides = sum(est_valide(note) for note in notes_finales)
    return 100 * valides / len(notes_finales)


def notes_evaluees(notes):
    # dropna enlève les lignes dont la note finale est vide (les absents)
    return notes.dropna(subset=["note_finale"])


def resume_cours(notes, cours):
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


def resume_etudiants(notes, etudiants, cours):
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
def resume_global(notes, etudiants, cours):
    # on enlève les absents : seules les notes évaluées comptent
    evaluees = notes_evaluees(notes)
    return {
        "nb_etudiants": len(etudiants),
        "nb_cours": len(cours),
        "nb_notes": len(notes),          # toutes les lignes, absents compris
        "nb_evalues": len(evaluees),     # sans les absents
        "moyenne": evaluees["note_finale"].mean(),
        "taux_reussite": taux_reussite(evaluees["note_finale"]),
    }