import json
import pytest
import os
from EjerciciosModulo3.Ejercicio_13 import (
    cargar_almacen,
    guardar_almacen,
    registrar_articulo,
    despachar_articulo,
    ARCHIVO_DATOS,
)


# === FIXTURE GENERAL ===
@pytest.fixture
def archivo_temp(tmp_path, monkeypatch):
    """Crea un archivo JSON temporal para pruebas."""
    ruta = tmp_path / "almacen.json"
    monkeypatch.setattr(
        "EjerciciosModulo3.Ejercicio_13.ARCHIVO_DATOS", str(ruta)
    )
    return ruta


# === TESTS DE CARGA Y GUARDADO ===
def test_cargar_almacen_vacio(archivo_temp):
    """Debe retornar lista vacía si el archivo no existe."""
    assert cargar_almacen() == []


def test_cargar_almacen_datos(archivo_temp):
    """Debe leer correctamente los datos guardados en JSON."""
    datos = [{"articulo": "Martillo", "unidades": 5, "costo": 12000}]
    with open(archivo_temp, "w", encoding="utf-8") as f:
        json.dump(datos, f)
    assert cargar_almacen() == datos


def test_guardar_almacen(archivo_temp):
    """Debe guardar los datos correctamente en el archivo JSON."""
    almacen = [{"articulo": "Taladro", "unidades": 3, "costo": 85000}]
    guardar_almacen(almacen)

    with open(archivo_temp, "r", encoding="utf-8") as f:
        datos = json.load(f)

    assert datos == almacen


# === TESTS DE REGISTRAR ARTICULO ===
def test_registrar_articulo_nuevo(archivo_temp):
    """Debe agregar un artículo nuevo al almacén."""
    almacen = []
    registrar_articulo(almacen, "Cemento", 10, 25000)

    with open(archivo_temp, "r", encoding="utf-8") as f:
        datos = json.load(f)

    assert len(datos) == 1
    assert datos[0]["articulo"] == "Cemento"
    assert datos[0]["unidades"] == 10
    assert datos[0]["costo"] == 25000


def test_registrar_articulo_existente_actualiza(archivo_temp):
    """Debe actualizar unidades y costo si el artículo ya existe."""
    almacen = [{"articulo": "Clavos", "unidades": 5, "costo": 1000}]
    guardar_almacen(almacen)

    registrar_articulo(almacen, "Clavos", 3, 1200)

    with open(archivo_temp, "r", encoding="utf-8") as f:
        datos = json.load(f)

    assert datos[0]["unidades"] == 8
    assert datos[0]["costo"] == 1200


# === TESTS DE DESPACHO DE ARTICULO ===
def test_despachar_articulo_valido(archivo_temp):
    """Debe descontar unidades cuando hay suficiente existencia."""
    almacen = [{"articulo": "Tubo PVC", "unidades": 10, "costo": 5000}]
    guardar_almacen(almacen)

    despachar_articulo(almacen, "Tubo PVC", 3)

    with open(archivo_temp, "r", encoding="utf-8") as f:
        datos = json.load(f)

    assert datos[0]["unidades"] == 7


def test_despachar_articulo_insuficiente(archivo_temp, capsys):
    """Debe mostrar mensaje si no hay suficiente existencia."""
    almacen = [{"articulo": "Arena", "unidades": 2, "costo": 15000}]
    guardar_almacen(almacen)

    despachar_articulo(almacen, "Arena", 5)
    capturado = capsys.readouterr().out

    assert "No hay suficiente existencia" in capturado
    with open(archivo_temp, "r", encoding="utf-8") as f:
        datos = json.load(f)
    assert datos[0]["unidades"] == 2  # No cambia


def test_despachar_articulo_inexistente(archivo_temp, capsys):
    """Debe mostrar mensaje si el artículo no existe."""
    almacen = [{"articulo": "Ladrillo", "unidades": 50, "costo": 500}]
    guardar_almacen(almacen)

    despachar_articulo(almacen, "Pintura", 1)
    capturado = capsys.readouterr().out

    assert "no existe" in capturado.lower()


# === TEST EXTRA DE DESPACHO EXACTO ===
def test_despachar_articulo_cantidad_exacta(archivo_temp):
    """Debe dejar unidades en 0 si se despacha todo el stock."""
    almacen = [{"articulo": "Cable", "unidades": 4, "costo": 2500}]
    guardar_almacen(almacen)

    despachar_articulo(almacen, "Cable", 4)

    with open(archivo_temp, "r", encoding="utf-8") as f:
        datos = json.load(f)

    assert datos[0]["unidades"] == 0