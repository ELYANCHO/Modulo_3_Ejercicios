import json
import pytest
from EjerciciosModulo3.Ejercicio_15 import (
    cargar_coleccion,
    guardar_coleccion,
    solicitar_ejemplar,
    retornar_ejemplar,
    localizar_ejemplar,
    mostrar_ejemplares_solicitados,
)


@pytest.fixture
def coleccion_temp(tmp_path):
    ruta = tmp_path / "coleccion.json"
    ejemplares = [
        {"codigo_ejemplar": "001", "nombre": "Cien Años de Soledad", "solicitado_por": None},
        {"codigo_ejemplar": "002", "nombre": "El Principito", "solicitado_por": "Ana"},
        {"codigo_ejemplar": "003", "nombre": "Don Quijote", "solicitado_por": None},
    ]
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(ejemplares, f, indent=4)
    return ruta


def test_cargar_y_guardar_coleccion(coleccion_temp):
    coleccion = cargar_coleccion(coleccion_temp)
    assert len(coleccion) == 3
    coleccion[0]["nombre"] = "Nuevo Título"
    guardar_coleccion(coleccion_temp, coleccion)
    nueva = cargar_coleccion(coleccion_temp)
    assert nueva[0]["nombre"] == "Nuevo Título"


def test_solicitar_ejemplar_disponible(coleccion_temp):
    coleccion = cargar_coleccion(coleccion_temp)
    assert solicitar_ejemplar(coleccion, "003", "Carlos") is True
    assert coleccion[2]["solicitado_por"] == "Carlos"


def test_solicitar_ejemplar_no_disponible(coleccion_temp):
    coleccion = cargar_coleccion(coleccion_temp)
    assert solicitar_ejemplar(coleccion, "002", "Pedro") is False


def test_retornar_ejemplar(coleccion_temp):
    coleccion = cargar_coleccion(coleccion_temp)
    assert retornar_ejemplar(coleccion, "002") is True
    assert coleccion[1]["solicitado_por"] is None


def test_localizar_ejemplar(capsys, coleccion_temp):
    coleccion = cargar_coleccion(coleccion_temp)
    resultados = localizar_ejemplar(coleccion, "Cien")
    salida = capsys.readouterr().out
    assert len(resultados) == 1
    assert "Cien Años de Soledad" in salida


def test_mostrar_ejemplares_solicitados(capsys, coleccion_temp):
    coleccion = cargar_coleccion(coleccion_temp)
    solicitados = mostrar_ejemplares_solicitados(coleccion)
    salida = capsys.readouterr().out
    assert len(solicitados) == 1
    assert "El Principito" in salida