from rich.table import Table
from rich.console import Console


def obtener_factor_corporal(kilos: float, metros: float) -> float:
    """
    Obtiene el factor de condición corporal

    Args:
        kilos (float): Kilos de la persona
        metros (float): Metros de estatura

    Returns:
        float: El factor corporal obtenido
    """

    if metros <= 0:
        raise ValueError("Los metros deben ser mayores a 0")

    factor = kilos / (metros**2)
    return factor


def evaluar_factor(factor: float) -> str:
    """
    Evalúa el factor y retorna su descripción.

    Args:
        factor (float): Factor de condición corporal

    Returns:
        str: Descripción del estado (Delgadez, Adecuado, Elevado, Crítico)
    """

    if factor < 18.5:
        return "Delgadez"
    elif 18.5 <= factor < 25:
        return "Adecuado"
    elif 25 <= factor < 30:
        return "Elevado"
    else:
        return "Crítico"


def presentar_datos(kilos: float, metros: float, factor: float, estado: str) -> None:
    """
    Presenta la información obtenida

    Args:
        kilos (float): Kilos de la persona
        metros (float): Metros de estatura
        factor (float): Factor calculado
        estado (str): Estado resultante
    """

    pantalla = Console()

    cuadro = Table(title="🏃 Evaluación de Condición Física 🏃")

    cuadro.add_column("Campo", style="bold cyan", justify="center")
    cuadro.add_column("Resultado", style="bold yellow", justify="center")

    cuadro.add_row("Kilos", f"{kilos:.2f}")
    cuadro.add_row("Metros", f"{metros:.2f}")
    cuadro.add_row("Factor", f"{factor:.2f}")
    cuadro.add_row("Estado", estado)

    pantalla.print(cuadro)


def iniciar() -> None:
    """
    Solicita información, obtiene el factor,
    evalúa y presenta los datos en pantalla.
    """

    try:
        kilos = float(input("Introduce tus kilos actuales: "))
        metros = float(input("Introduce tu estatura en metros: "))

        factor = obtener_factor_corporal(kilos, metros)
        estado = evaluar_factor(factor)

        presentar_datos(kilos, metros, factor, estado)

    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    iniciar()