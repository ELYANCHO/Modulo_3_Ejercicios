from EjerciciosModulo3.Ejercicio_8 import extraer_terminos_extensos, calcular_tamaño_terminos

def test_extraer_terminos_extensos():
    """
    Verifica que se filtren correctamente los términos con más de 5 caracteres
    """
    cadena = "Hola me llamo Tatiana y estoy programando en Python"
    resultado = extraer_terminos_extensos(cadena)
    assert "TATIANA" in resultado
    assert all(len(termino) > 5 for termino in resultado)

def test_calcular_tamaño_terminos():
    """
    Verifica que se calcule correctamente la longitud de cada término
    """
    terminos = ["PYTHON", "PROGRAMACION"]
    resultado = calcular_tamaño_terminos(terminos)
    assert resultado["PYTHON"] == 6
    assert resultado["PROGRAMACION"] == 12