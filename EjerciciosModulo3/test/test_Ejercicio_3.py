from EjerciciosModulo3.Ejercicio_3 import inicializar_acumulador

def test_acumuladores_independientes():
    """
    Verifica que cada acumulador sea independiente
    """

    acumulador1 = inicializar_acumulador()
    acumulador2 = inicializar_acumulador()

    assert acumulador1() == 1
    assert acumulador1() == 2
    assert acumulador2() == 1
    assert acumulador1() == 3
    assert acumulador2() == 2

def test_suma_correcta():
    """
    Verifica que el acumulador sume correctamente
    """

    acumulador = inicializar_acumulador()
    resultados = [acumulador() for _ in range(5)]
    assert resultados == [1, 2, 3, 4, 5]

def test_tipo_retorno():
    """
    Verifica que la función retorne un entero
    """
    acumulador = inicializar_acumulador()
    cantidad = acumulador()
    assert isinstance(cantidad, int)