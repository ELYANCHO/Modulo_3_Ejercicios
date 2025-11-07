from EjerciciosModulo3.Ejercicio_2 import generar_ficha

def test_generar_ficha_con_datos():
    """
    Verifica que la función funcione correctamente con todos los datos
    """
    resultado = generar_ficha(
        "Tatiana",
        25,
        "Cocinar", "Dormir",
        facebook="@tattys",
        instagram="@tattys"
    )

    assert "Tatiana" in resultado
    assert "Cocinar" in resultado
    assert "Dormir" in resultado


def test_generar_ficha_sin_datos():
    """
    Verifica el comportamiento cuando no se ingresan intereses ni plataformas
    """
    resultado = generar_ficha("Laura", 30)
    assert "Sin registrar" in resultado
    assert "Sin agregar" in resultado