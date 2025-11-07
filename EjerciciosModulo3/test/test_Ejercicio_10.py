from EjerciciosModulo3.Ejercicio_10 import recorrer_datos
import pytest

def test_recorrer_lista_simple(capsys: pytest.CaptureFixture) -> None:
    """
    Prueba una lista simple con elementos anidados.
    Args:
        capsys (pytest.CaptureFixture): Captura la salida impresa en consola.
    """
    datos = [1, [2, 3]]
    recorrer_datos(datos)
    salida = capsys.readouterr().out

    # Verifica que se imprimen los valores esperados
    assert "1" in salida
    assert "2" in salida
    assert "3" in salida
    assert "Nivel" in salida


def test_recorrer_valor_simple(capsys: pytest.CaptureFixture) -> None:
    """
    Cuando el valor no es una estructura iterable.
    """
    datos = 42
    recorrer_datos(datos)
    salida = capsys.readouterr().out

    assert "Contenido" in salida
    assert "42" in salida
    assert "Nivel" in salida