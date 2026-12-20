"""Chargement des fichiers CSV."""

import os

import pandas as pd


def charger_etudiants(dossier_donnees):
    return pd.read_csv(os.path.join(dossier_donnees, "etudiants.csv"))


def charger_cours(dossier_donnees):
    """Charge cours.csv."""
    return pd.read_csv(os.path.join(dossier_donnees, "cours.csv"))


def charger_notes(dossier_donnees):
    return pd.read_csv(os.path.join(dossier_donnees, "notes.csv"))
