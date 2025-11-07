from typing import Callable
import re
from rich.table import Table
from rich.console import Console

def filtrar_elementos(lista:list,criterio:Callable[[object],bool])-> list:
    """
    Filtra los elementos de una lista según un criterio y retorna
    una nueva lista con los elementos que cumplen el criterio

    Args:
        lista(list): Lista de elementos a filtrar
        criterio (Callable[[object],bool]): Función que recibe un elemento y
        retorna True si cumple el criterio o False si no.
    Returns:
        list: Nueva lista con los elementos que pasaron el filtro
    """

    elementos_aprobados:list=[]

    for item in lista:
        if criterio(item):
            elementos_aprobados.append(item)

    return elementos_aprobados

def correo_correcto(correo:str) ->bool:
    """
    Verifica si un correo electrónico tiene estructura correcta

    Args:
         correo(str): Dirección de correo electrónico a verificar

    Returns:
        bool: True si el correo tiene estructura correcta, False si no
    """

    plantilla=r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return bool (re.match(plantilla,correo))

def supera_limite(cantidad:int)->bool:

    """
    Comprueba si una cantidad supera el límite de 10

    Args:
        cantidad (int): Cantidad que se va a comprobar

    Returns:
        bool: True si la cantidad supera 10, False si no
    """

    return cantidad>10

if __name__ == "__main__":

    pantalla = Console()

    correos=["Tatiana@gmail.com","invalido@","otro@correo.com","test.com"]
    cantidades =[5,12,3,20,10,25]

    correos_aprobados=filtrar_elementos(correos,correo_correcto)
    cantidades_aprobadas=filtrar_elementos(cantidades,supera_limite)

    cuadro=Table(title="🔍 Resultados de filtrado",show_lines=True)

    cuadro.add_column("Tipo de Información",style="bold cyan")
    cuadro.add_column("Original",style="purple")
    cuadro.add_column("Filtrado",style="bold blue")


    cuadro.add_row("Correos",str(correos),str(correos_aprobados))
    cuadro.add_row("Cantidades",str(cantidades),str(cantidades_aprobadas))

    pantalla.print(cuadro)