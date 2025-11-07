from typing import Any,Union
from rich.console import Console
from rich.tree import Tree

pantalla=Console()

def recorrer_datos(dato:Any,nivel:int=1,diagrama:Union[Tree,None]=None)->None:
    """
    Recorre de forma recursiva datos anidados como listas, diccionarios, tuplas, etc.

    Args:
         dato (Any): Dato o conjunto de datos a recorrer
         nivel(int,opcional): Profundidad actual del recorrido. Por defecto 1
         diagrama (Tree | none,opcional): Representación visual en forma de árbol
    """

    if diagrama is None:
        diagrama =Tree(f"[bold magenta]🌲 Recorrido recursivo [/bold magenta]")

    if isinstance(dato,dict):
        nodo = diagrama.add(f"[cyan]📚 Diccionario (nivel {nivel}) [/cyan] ")
        for llave,contenido in dato.items():
            nodo_hijo=nodo.add(f"[yellow] {llave}[/yellow]->[white]{type(contenido).__name__}[/white]")
            recorrer_datos(contenido,nivel +1, nodo_hijo)

    elif isinstance(dato,(list,tuple,set)):
        nodo=diagrama.add(f"[green]📁 Colección (nivel {nivel})[/green] ")
        for posicion,elemento in enumerate(dato,start=1):
            nodo_hijo=nodo.add(f"[purple] Ítem {posicion}[/purple]")
            recorrer_datos(elemento,nivel +1,nodo_hijo)

    else:
        diagrama.add(
            f"[white]💠 Contenido: [bold] {dato}[/bold], Nivel: [bold cyan] {nivel}[/bold cyan]"
        )

    if nivel == 1:
        pantalla.print(diagrama)

if __name__ == "__main__":
    pantalla.print("[bold green]🔎 Navegador de Datos 🔎 [/bold green]\n")

    datos =[1,[2,3],{"a":4,"b":[5,{"c":6}]}]

    pantalla.print(f"[bold yellow] 📦 Datos a navegar: [/bold yellow]{datos}")
    pantalla.print("\n[bold cyan]🔍 Visualización: [/bold cyan]\n")

    recorrer_datos(datos)