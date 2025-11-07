from typing import Callable
from rich.console import Console
from rich.table import Table

def inicializar_acumulador () -> Callable [[],int]:
    """
    Inicializa un acumulador independiente que registra cuántas veces ha sido invocado

    Returns:
        Callable [[],int]: una función interna que suma y retorna el valor acumulado
    """

    valor=0

    def sumar()->int:
        """
        Suma una unidad al acumulador y lo retorna.

        Returns:
             int: El número acumulado después de sumar.
        """
        nonlocal valor #modifica la variable "valor" que está en el ámbito externo
        valor+=1
        return valor

    return sumar

def presentar_acumuladores(datos:dict[str,list[int]]) ->None:
    """
    Presenta los datos de varios acumuladores en formato tabla

    Args:
        datos(dict[str,list[int]]):
        diccionario donde las claves son los nombres de los acumuladores y los valores
        son listas con los datos de las invocaciones de cada acumulador
    """
    pantalla=Console()


    reporte=Table(
        title="📈 Reporte de Acumuladores",
        header_style="bold magenta",
        show_header=True,
    )

    reporte.add_column("Acumulador",style="cyan",justify="center")
    reporte.add_column("Invocaciones Ejecutadas",style="white")

    for etiqueta,numeros in datos.items():
        numeros_texto=", ".join(map(str,numeros))
        reporte.add_row(etiqueta,numeros_texto)

    pantalla.print(reporte)

if __name__ == "__main__":

    pantalla=Console()

    pantalla.print("[bold green]🔢 Demostración de acumuladores 🔢 [/bold green]\n")

    acumulador_x=inicializar_acumulador()
    acumulador_y=inicializar_acumulador()

    datos={
        "Acumulador X":[acumulador_x(),acumulador_x(),acumulador_x()],
        "Acumulador Y":[acumulador_y(),acumulador_y()],
        "Acumulador X (nuevamente)":[acumulador_x()],
    }

    presentar_acumuladores(datos)