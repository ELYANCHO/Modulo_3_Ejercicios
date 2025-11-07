from functools import reduce
from typing import List
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.table import Table

pantalla = Console()

def acumular_valores(valores:list[int])->int:
    """
    Calcula el acumulado de una lista de valores usando reduce

    Args:
        valores (List[int]): Lista de valores a acumular

    Returns:
        int: Resultado del acumulado total
    """
    return reduce(lambda x, y: x + y, valores)

def unir_fragmentos(segmentos:List[str])->str:

    """
    Une los elementos de una lista de strings en una sola cadena

    Args:
        segmentos (List[str]): Lista de pedazos de texto

    Returns:
        str: Cadena completa resultante
    """

    return reduce(lambda x, y: x + y, segmentos)

def presentar_operaciones(valores:List[int],segmentos:List[str])->None:

    """
    Presenta las operaciones realizadas
    
    Args:
        valores(List[int]): Lista de valores a acumular
        segmentos (List[str]): Lista de pedazos de texto a unir
    """

    total_acumulado=acumular_valores(valores)
    cadena_completa=unir_fragmentos(segmentos)

    cuadro=Table(
        title="🔢 Operaciones con reduce()",
        title_style="bold white on magenta",
        header_style="bold magenta",
        border_style="bright_blue"
    )

    cuadro.add_column("Operación",style="cyan",justify="center")
    cuadro.add_column("Resultado",style="yellow",justify="center")


    cuadro.add_row("➕ Acumulación",str(total_acumulado))
    cuadro.add_row("🔗 Unión",cadena_completa)

    pantalla.print(cuadro)

def ejecutar()->None:
    """
    Función principal que ejecuta el flujo completo del programa
    """

    pantalla.print(
        Panel.fit(
            Text("⚙️ Reduce en funcionamiento ⚙️",style="bold white on purple"),
            border_style="bright_magenta",
            title="🎯 Programa funcional",
        )
    )

    valores=[1,2,3,4,5]

    segmentos=["Hola", " ","SENA","!"]

    presentar_operaciones(valores,segmentos)

if __name__ == "__main__":
    ejecutar()