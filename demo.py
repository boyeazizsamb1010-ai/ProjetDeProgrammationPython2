from analyse_etudiants import (
    charger_cours, charger_etudiants, charger_notes, notes_evaluees, taux_reussite,
)

try:
    etudiants = charger_etudiants("donnees")
    cours = charger_cours("donnees")
    notes = charger_notes("donnees")
except (FileNotFoundError, ValueError) as erreur:
    print(f"Impossible de charger les données : {erreur}")
else:
    evaluees = notes_evaluees(notes)
    print(f"Étudiants : {len(etudiants)}")
    print(f"Cours : {len(cours)}")
    print(f"Notes : {len(notes)}")
    print(f"Moyenne générale : {evaluees['note_finale'].mean():.2f}")
    print(f"Taux de réussite : {taux_reussite(evaluees['note_finale']):.2f} %")
