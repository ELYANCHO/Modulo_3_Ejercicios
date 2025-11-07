from EjerciciosModulo3.Ejercicio_4 import filtrar_elementos, supera_limite, correo_correcto

def test_correo_correcto():
    assert correo_correcto("test@gmail.com") is True
    assert correo_correcto("Correo_invalido") is False

def test_supera_limite():
    assert supera_limite(15) is True
    assert supera_limite(5) is False

def test_filtrar_elementos_correos():
    datos = ["tatis@gmail.com", "otro.com"]
    resultado = filtrar_elementos(datos, correo_correcto)
    assert resultado == ["tatis@gmail.com"]

def test_filtrar_elementos_cantidades():
    datos = [3, 12, 15, 7]
    resultado = filtrar_elementos(datos, supera_limite)
    assert resultado == [12, 15]