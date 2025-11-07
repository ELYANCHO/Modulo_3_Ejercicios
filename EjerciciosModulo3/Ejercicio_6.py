from typing import Any
from rich.console import Console
from rich.table import Table

pantalla = Console()

def calcular_rebaja(articulos:list[dict[str,Any]])->list[float]:
    """
    Calcula una rebaja del 10% a los valores de una lista de artículos

    Args:
        articulos(list[dict[str,Any]]): Lista de diccionarios, donde cada uno contiene:
        -'descripcion'(str): la descripción del artículo
        -'valor'(float o int): el valor original del artículo

    Returns:
        list[float]: Nueva lista con los valores actualizados después de calcular la rebaja
        del 10%
    """

    valores_rebajados=list(map(lambda a:round(a["valor"]*0.9,2),articulos))

    return valores_rebajados

def presentar_cuadro(articulos:list[dict[str,Any]],valores_rebajados:list[float])->None:
    """
    Presenta el cuadro con los artículos originales y sus valores con rebaja

    Args:
         articulos(list[dict[str,Any]]): Lista de artículos con descripción y valor
         valores_rebajados(list[float]): Lista de valores con rebaja
    """

    cuadro = Table(
        title="🏷️ [bold magenta] Artículos con Rebaja del 10% [/bold magenta]",
        header_style="bold white on black",
        title_style="bold magenta",
        border_style="bright_magenta",
    )

    cuadro.add_column("Artículo",justify="center",style="cyan")
    cuadro.add_column("Valor Original",justify="center",style="yellow")
    cuadro.add_column("Valor con Rebaja",justify="center",style="green")

    for articulo, valor_reb in zip(articulos,valores_rebajados):
        cuadro.add_row(
            articulo["descripcion"],
            f"${articulo['valor']:,}",
            f"${valor_reb:,.2f}",
        )

    pantalla.print(cuadro)

if __name__=="__main__":

    articulos=[
        {"descripcion":"Camisa","valor":50000},
        {"descripcion":"Pantalón","valor":80000},
        {"descripcion":"Zapatos","valor":120000},
    ]

    valores_reb =calcular_rebaja(articulos)
    presentar_cuadro(articulos,valores_reb)