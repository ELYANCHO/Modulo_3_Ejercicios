import pytest
from EjerciciosModulo3.Ejercicio_1 import obtener_factor_corporal, evaluar_factor


def test_obtener_factor_corporal_correcto():
    """
    Verifica que el factor corporal se obtenga correctamente
    """
    resultado = obtener_factor_corporal(70, 1.75)
    assert round(resultado, 2) == 22.86


def test_obtener_factor_corporal_metros_invalidos():
    """
    Verifica que se lance un error si los metros son cero o negativos
    """
    with pytest.raises(ValueError):
        obtener_factor_corporal(70, 0)


def test_evaluar_factor_delgadez():
    assert evaluar_factor(17.0) == "Delgadez"


def test_evaluar_factor_adecuado():
    assert evaluar_factor(22.0) == "Adecuado"


def test_evaluar_factor_elevado():
    assert evaluar_factor(27.5) == "Elevado"


def test_evaluar_factor_critico():
    assert evaluar_factor(31.5) == "Crítico"