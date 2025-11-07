from EjerciciosModulo3.Ejercicio_5 import obtener_impuesto, modificar_porcentaje, porcentaje_impuesto

def test_calculo_inicial():
    """
    Verifica que el cálculo del impuesto inicial (19%) sea correcto
    """
    valor_inicial = 100.0
    resultado = obtener_impuesto(valor_inicial)
    assert round(resultado, 2) == 19.0

def test_actualizar_porcentaje():
    """
    Verifica que se pueda modificar el porcentaje y calcular correctamente
    """
    modificar_porcentaje(0.25)
    valor_inicial = 100.0
    resultado = obtener_impuesto(valor_inicial)
    assert round(resultado, 2) == 25.0