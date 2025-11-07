from EjerciciosModulo3.Ejercicio_9 import acumular_valores, unir_fragmentos
import pytest

def test_acumular_valores_positivos():
    """
    Suma de una lista de enteros positivos
    """
    valores = [1, 2, 3, 4, 5]
    resultado = acumular_valores(valores)
    assert resultado == 15

def test_acumular_valores_incluye_negativos():
    """
    Verifica que la función maneja números negativos correctamente.
    """
    valores = [10, -5, 3]
    resultado = acumular_valores(valores)
    assert resultado == 8

def test_acumular_valores_unico_elemento():
    """
    Lista con un solo número.
    """
    valores = [7]
    resultado = acumular_valores(valores)
    assert resultado == 7

def test_unir_fragmentos_basico():
    """
    Concatenación de palabras.
    """
    segmentos = ["Hola", " ", "SENA", "!"]
    resultado = unir_fragmentos(segmentos)
    assert resultado == "Hola SENA!"