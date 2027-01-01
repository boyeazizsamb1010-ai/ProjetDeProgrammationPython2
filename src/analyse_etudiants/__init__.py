"""Analyse des résultats d'étudiants : chargement, calculs et rapports."""

from .analyse import (
    calculer_note_finale,
    est_valide,
    notes_evaluees,
    resume_cours,
    resume_etudiants,
    resume_global,
    taux_reussite,
    resume_notes,
    meilleurs_etudiants,
)
from .chargement import charger_cours, charger_etudiants, charger_notes
from .rapport import executer, generer_rapports

__all__ = [
    "charger_etudiants",
    "charger_cours",
    "charger_notes",
    "calculer_note_finale",
    "est_valide",
    "taux_reussite",
    "notes_evaluees",
    "resume_global",
    "resume_cours",
    "resume_etudiants",
    "generer_rapports",
    "executer",
    "resume_notes",
    "meilleurs_etudiants",
]