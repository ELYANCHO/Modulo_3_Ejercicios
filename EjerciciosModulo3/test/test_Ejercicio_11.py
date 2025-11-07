from EjerciciosModulo3.Ejercicio_11 import añadir_nota, cargar_notas, archivo_notas
import os
import pytest

@pytest.fixture(autouse=True)
def limpiar_archivo():
    """
    Fixture que limpia o elimina el archivo Notas.txt antes y después de cada prueba.
    """
    if os.path.exists(archivo_notas):
        os.remove(archivo_notas)
    yield
    if os.path.exists(archivo_notas):
        os.remove(archivo_notas)

def test_añadir_nota_crea_archivo_y_guarda_contenido():
    """
    Prueba que al añadir una nota se cree el archivo y se guarde correctamente.
    """
    nota = "Hacer ejercicios"
    añadir_nota(nota)

    assert os.path.exists(archivo_notas), "El archivo de notas no se creó."

    notas = cargar_notas()
    assert nota in notas, "La nota no se guardó correctamente."


def test_cargar_notas_devuelve_lista_correcta():
    """
    Prueba que cargar_notas devuelva una lista con todas las notas.
    """
    notas_prueba = ["Comprar pan", "Estudiar Python"]
    for nota in notas_prueba:
        añadir_nota(nota)

    notas = cargar_notas()
    assert notas == notas_prueba, "Las notas leídas no coinciden con las esperadas."


def test_cargar_notas_con_archivo_vacio():
    """
    Prueba que si el archivo está vacío, se devuelva una lista vacía.
    """
    open(archivo_notas, "w").close()  # Crear archivo vacío
    notas = cargar_notas()
    assert notas == [], "Debería devolver una lista vacía si no hay notas."