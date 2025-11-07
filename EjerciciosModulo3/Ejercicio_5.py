from typing import NoReturn
from rich.table import Table
from rich.console import Console

porcentaje_impuesto:float =0.19

def obtener_impuesto(valor_inicial:float)->float:
    """
    Obtiene el monto del impuesto usando el porcentaje global

    Args:
        valor_inicial(float): Valor del artículo sin impuesto

    Returns:
        float: Monto del impuesto obtenido
    """

    return valor_inicial*porcentaje_impuesto

def modificar_porcentaje(nuevo_porcentaje:float)->None:
    """
    Modifica la variable global porcentaje_impuesto con un nuevo valor

    Args:
        nuevo_porcentaje(float): Nuevo porcentaje del impuesto

    Returns:
        None
    """

    global porcentaje_impuesto

    porcentaje_impuesto =nuevo_porcentaje


def presentar_resumen(valor:float)->NoReturn:
    """
    Presenta el cálculo del impuesto

    Args:
         valor(float): Valor inicial del artículo sin impuesto
    """

    pantalla = Console()
    resumen=Table(
        title= "🧾 Resumen de Impuesto",
        header_style="bold magenta"
    )

    resumen.add_column("Concepto",justify="left",style="cyan",no_wrap=True)
    resumen.add_column("Monto",justify="right",style="white")


    impuesto=obtener_impuesto(valor)

    resumen.add_row("Valor inicial", f"$ {valor:.2f}")
    resumen.add_row("Porcentaje", f"{porcentaje_impuesto*100:.2f}%")
    resumen.add_row("Impuesto",f"${impuesto:.2f}")
    resumen.add_row("Total Final",f"${valor +impuesto:.2f}")

    pantalla.print(resumen)

if __name__ == "__main__":
    pantalla=Console()

    pantalla.print("[bold blue]🧮 Calculadora de Impuestos 🧮 [/bold blue]\n")
    valor=float(input("Escribe el valor inicial del artículo: "))

    presentar_resumen(valor)

    pantalla.print("\n[bold green]⚙️  Modificar porcentaje de impuesto [/bold green]\n")

    nuevo_porcentaje=float(input("Escribe el nuevo porcentaje (ejemplo 0.19): "))

    modificar_porcentaje(nuevo_porcentaje)

    pantalla.print("\n[bold yellow]📌 Cálculo con el porcentaje modificado: [/bold yellow]\n")
    presentar_resumen(valor)