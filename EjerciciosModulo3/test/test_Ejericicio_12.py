import pytest
from EjerciciosModulo3.Ejercicio_12 import procesar_csv


def test_procesar_csv_valores_correctos(tmp_path):
    # Crear un CSV temporal de prueba
    archivo_prueba = tmp_path / "alumnos.csv"
    archivo_prueba.write_text(
        "nombre,edad,puntaje\n"
        "Ana,20,4.5\n"
        "Luis,22,3.8\n"
        "Marta,19,4.9\n"
        "Carlos,21,2.7\n"
    )

    # Ejecutar la función
    resultados = procesar_csv(str(archivo_prueba), "puntaje")

    # Comprobar resultados
    assert isinstance(resultados, dict)
    assert round(resultados["Media"], 2) == 3.98
    assert resultados["Mayor"] == 4.9
    assert resultados["Menor"] == 2.7


def test_procesar_csv_campo_invalido(tmp_path):
    archivo_prueba = tmp_path / "alumnos.csv"
    archivo_prueba.write_text("nombre,edad,puntaje\nAna,20,4.5\nLuis,22,3.8\n")

    # Si el campo no existe, debe lanzar KeyError
    with pytest.raises(KeyError):
        procesar_csv(str(archivo_prueba), "nota")


def test_procesar_csv_campo_vacio(tmp_path):
    archivo_prueba = tmp_path / "alumnos.csv"
    archivo_prueba.write_text("nombre,edad,nota\nAna,20,\nLuis,22,\n")

    # Si el campo está vacío, debe lanzar ValueError
    with pytest.raises(ValueError):
        procesar_csv(str(archivo_prueba), "nota")