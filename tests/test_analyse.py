import pandas as pd
import pytest

from analyse_etudiants.analyse import calculer_note_finale, taux_reussite


def test_calculer_note_finale_cas_normal():
    # 0,4 x 12 + 0,6 x 14 = 4,8 + 8,4 = 13,2
    assert calculer_note_finale(12, 14) == 13.2


@pytest.mark.parametrize("controle_continu, examen", [(25, 12), (12, 25), (-1, 12), (12, 20.5)])
def test_calculer_note_finale_refuse_hors_intervalle(controle_continu, examen):
    with pytest.raises(ValueError, match="entre 0 et 20"):
        calculer_note_finale(controle_continu, examen)


@pytest.mark.parametrize("controle_continu, examen", [("12", 14), (12, None), (True, 14)])
def test_calculer_note_finale_refuse_pas_un_nombre(controle_continu, examen):
    with pytest.raises(TypeError, match="doit être un nombre"):
        calculer_note_finale(controle_continu, examen)


def test_taux_reussite_refuse_une_serie_vide():
    with pytest.raises(ValueError, match="vide"):
        taux_reussite(pd.Series([], dtype=float))