import json
import csv
import os
import pytest
from EjerciciosModulo3.Ejercicio_14 import (
    cargar_csv,
    cargar_json,
    crear_informe,
)


# === FIXTURES ===
@pytest.fixture
def archivos_temporales(tmp_path):
    """Crea archivos CSV y JSON temporales con datos de prueba."""
    ruta_csv = tmp_path / "participantes.csv"
    ruta_json = tmp_path / "talleres.json"
    ruta_informe = tmp_path / "informe.txt"

    # Crear CSV temporal
    with open(ruta_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "nombre", "edad"])
        writer.writerow(["1", "Ana", "20"])
        writer.writerow(["2", "Luis", "22"])
        writer.writerow(["3", "Camila", "19"])

    # Crear JSON temporal
    talleres = [
        {"nombre": "Matemáticas", "participantes": ["1", "2"]},
        {"nombre": "Programación", "participantes": ["2", "3"]},
        {"nombre": "Física", "participantes": ["1"]},
    ]
    with open(ruta_json, "w", encoding="utf-8") as f:
        json.dump(talleres, f, indent=4)

    return ruta_csv, ruta_json, ruta_informe


# === TESTS DE LECTURA ===
def test_cargar_csv(archivos_temporales):
    """Debe leer correctamente los datos del archivo CSV."""
    ruta_csv, _, _ = archivos_temporales
    participantes = cargar_csv(ruta_csv)
    assert len(participantes) == 3
    assert participantes[0]["nombre"] == "Ana"


def test_cargar_json(archivos_temporales):
    """Debe leer correctamente los datos del archivo JSON."""
    _, ruta_json, _ = archivos_temporales
    talleres = cargar_json(ruta_json)
    assert len(talleres) == 3
    assert talleres[0]["nombre"] == "Matemáticas"


# === TEST DE GENERACIÓN DE INFORME ===
def test_crear_informe(archivos_temporales, capsys):
    """Debe generar un archivo informe.txt con los datos combinados."""
    ruta_csv, ruta_json, ruta_informe = archivos_temporales

    participantes = cargar_csv(ruta_csv)
    talleres = cargar_json(ruta_json)
    crear_informe(participantes, talleres, ruta_informe)

    # Verificar que el archivo se creó
    assert os.path.exists(ruta_informe)

    # Leer contenido del informe
    with open(ruta_informe, "r", encoding="utf-8") as f:
        contenido = f.read()

    assert "Ana" in contenido
    assert "Matemáticas" in contenido
    assert "Luis" in contenido
    assert "Programación" in contenido

    # Verificar salida en consola
    salida = capsys.readouterr().out
    assert "📋 Informe de Talleres por Participante" in salida
    assert "✔️ Informe creado correctamente" in salida