from typing import List,Dict
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text

def extraer_terminos_extensos(cadena:str)->List[str]:
    """
    Genera una lista de términos de la cadena que tengan más de 5 caracteres
    y los convierte a mayúsculas

    Args:
        cadena (str): Cadena que se recibe para procesar

    Returns:
        List[str]: Lista de términos en mayúsculas con una longitud >5
    """

    return [termino.upper() for termino in cadena.split() if len(termino)>5]

def calcular_tamaño_terminos(terminos:List[str])->Dict[str,int]:
    """
    Crea un diccionario donde cada término es la clave y su tamaño el valor

    Args:
        terminos(List[str]): Lista de términos en Mayúsculas

    Returns:
        Dict[str,int]: Diccionario con los términos y su tamaño
    """
    return {termino: len(termino)for termino in terminos}

def presentar_reporte(datos:Dict[str,int])->None:

    """
    Presenta los resultados

    Args:
        datos(Dict[str,int]): Diccionario con los términos y su tamaño

    Returns:
        None
    """

    pantalla=Console()

    reporte=Table(
        title="📖 Tamaño de términos extensos en mayúsculas",
        style="bright_cyan",
        border_style="magenta"
    )

    reporte.add_column("Término",justify="center",style="bold yellow")
    reporte.add_column("Tamaño",justify="center",style="bold green")


    for termino,tamaño in datos.items():
        reporte.add_row(termino,str(tamaño))

    pantalla.print(reporte)

pantalla=Console()

def iniciar()->None:

    """
    Funcion principal que ejecuta el flujo completo del programa
    """

    pantalla.print(
        Panel.fit(
             Text("🔄 Transformación de Información 🔧",style="bold white on pink"),
             border_style="bright_magenta",
             title="⚡ Procesamiento de Cadenas ⚡"
         )
     )

    cadena=pantalla.input("[bold purple]✏️ Introduce una cadena: [/bold purple]")


    terminos_seleccionados=extraer_terminos_extensos(cadena)
    tamaños=calcular_tamaño_terminos(terminos_seleccionados)


    pantalla.print("\n [bold cyan] Resultados [/bold cyan]\n")
    presentar_reporte(tamaños)

if __name__=="__main__":
    iniciar()