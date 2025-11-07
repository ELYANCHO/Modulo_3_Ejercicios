from EjerciciosModulo3.Ejercicio_6 import calcular_rebaja

def test_calcular_rebaja_correcto():
    """
    Verifica que la rebaja del 10% se aplique correctamente a un artículo.
    """
    articulos = [{"descripcion": "camisa", "valor": 100}]
    resultado = calcular_rebaja(articulos)
    assert resultado == [90.0]

def test_calcular_rebaja_lista_vacia():
    """
    Verifica que devuelva una lista vacía si no hay artículos
    """
    articulos = []
    resultado = calcular_rebaja(articulos)
    assert resultado == []

def test_calcular_rebaja_multiples_articulos():
    """
    Verifica que funcione correctamente con varios artículos
    """
    articulos = [
        {"descripcion": "Blusa", "valor": 100},
        {"descripcion": "Medias", "valor": 200},
        {"descripcion": "Corbata", "valor": 300},
    ]
    resultado = calcular_rebaja(articulos)
    assert resultado == [90.0, 180.0, 270.0]