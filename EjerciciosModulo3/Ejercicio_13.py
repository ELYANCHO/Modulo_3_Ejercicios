import json
import os
from rich.console import Console
from rich.table import Table

ARCHIVO_DATOS = "almacen.json"
terminal = Console()


def cargar_almacen():
    """
    Carga el almacén desde el archivo JSON especificado en ARCHIVO_DATOS.

    Returns:
        list[dict]: Una lista de diccionarios que representan los artículos
        del almacén. Cada diccionario contiene las claves:
        - "articulo" (str): nombre del artículo
        - "unidades" (int): unidades disponibles
        - "costo" (float): costo por unidad

    Si el archivo no existe o está corrupto, devuelve una lista vacía.
    """
    if os.path.exists(ARCHIVO_DATOS):
        with open(ARCHIVO_DATOS, "r", encoding="utf-8") as archivo:
            try:
                return json.load(archivo)
            except json.JSONDecodeError:
                terminal.print(
                    "[red]Error:[/red] El archivo JSON está corrupto. "
                    "Se iniciará un almacén vacío."
                )
                return []
    else:
        return []


def guardar_almacen(almacen):
    """
    Guarda el almacén actual en el archivo JSON especificado.

    Args:
        almacen (list[dict]): Lista de artículos a guardar. Cada artículo
        debe contener las claves "articulo", "unidades" y "costo".

    Este proceso sobrescribe completamente el archivo JSON existente.
    """
    with open(ARCHIVO_DATOS, "w", encoding="utf-8") as archivo:
        json.dump(almacen, archivo, indent=4, ensure_ascii=False)


def registrar_articulo(almacen, articulo, unidades, costo):
    """
    Registra un artículo nuevo o actualiza sus unidades y costo si ya existe.

    Args:
        almacen (list[dict]): Lista actual del almacén.
        articulo (str): Nombre del artículo.
        unidades (int): Unidades a registrar.
        costo (float): Costo por unidad.

    Efectos secundarios:
        - Modifica el almacén en memoria.
        - Guarda los cambios en el archivo JSON.
        - Muestra un mensaje en terminal usando `rich`.
    """
    for item in almacen:
        if item["articulo"].lower() == articulo.lower():
            item["unidades"] += unidades
            item["costo"] = costo  # actualiza el costo por si cambió
            terminal.print(f"[yellow]Artículo '{articulo}' actualizado.[/yellow]")
            guardar_almacen(almacen)
            return

    almacen.append({"articulo": articulo, "unidades": unidades, "costo": costo})
    guardar_almacen(almacen)
    terminal.print(f"[green]Artículo '{articulo}' registrado correctamente.[/green]")


def despachar_articulo(almacen, articulo, unidades):
    """
    Realiza un despacho restando unidades del artículo indicado.

    Args:
        almacen (list[dict]): Lista actual del almacén.
        articulo (str): Nombre del artículo a despachar.
        unidades (int): Número de unidades a despachar.

    Efectos secundarios:
        - Disminuye las unidades del artículo si hay suficiente existencia.
        - Guarda los cambios en el archivo JSON.
        - Muestra mensajes de error o confirmación en terminal.

    Casos:
        - Si no existe el artículo → muestra mensaje rojo.
        - Si hay existencia insuficiente → muestra advertencia.
    """
    for item in almacen:
        if item["articulo"].lower() == articulo.lower():
            if item["unidades"] >= unidades:
                item["unidades"] -= unidades
                guardar_almacen(almacen)
                terminal.print(
                    f"[cyan]Despacho realizado: {unidades} unidades de '{articulo}'.[/cyan]"
                )
                return
            else:
                terminal.print(f"[red]No hay suficiente existencia de '{articulo}'.[/red]")
                return
    terminal.print(f"[red]El artículo '{articulo}' no existe en el almacén.[/red]")


def presentar_almacen(almacen):
    """
    Presenta el almacén actual en una tabla con formato usando Rich.

    Args:
        almacen (list[dict]): Lista de artículos a presentar.

    La tabla incluye:
        - Nombre del artículo
        - Unidades disponibles
        - Costo en COP (pesos colombianos)

    Si el almacén está vacío, muestra un mensaje de advertencia.
    """
    cuadro = Table(title="📦 Almacén Actual")
    cuadro.add_column("Artículo", style="bold cyan")
    cuadro.add_column("Unidades", justify="right")
    cuadro.add_column("Costo (COP)", justify="right")

    if not almacen:
        terminal.print("[yellow]El almacén está vacío.[/yellow]")
        return

    for item in almacen:
        cuadro.add_row(
            item["articulo"], str(item["unidades"]), f"${item['costo']:.2f}"
        )

    terminal.print(cuadro)


if __name__ == "__main__":
    """
    Ejecuta la interfaz de línea de comandos del Sistema de Almacén.

    Permite al usuario:
        1. Presentar el almacén
        2. Registrar un artículo
        3. Despachar un artículo
        4. Salir del programa
    """
    almacen = cargar_almacen()

    while True:
        terminal.print("\n[bold blue]--- SISTEMA DE ALMACÉN ---[/bold blue]")
        terminal.print("1. Presentar almacén")
        terminal.print("2. Registrar artículo")
        terminal.print("3. Despachar artículo")
        terminal.print("4. Salir")

        opcion = input("\nElige una opción: ")

        if opcion == "1":
            presentar_almacen(almacen)
        elif opcion == "2":
            articulo = input("Nombre del artículo: ")
            unidades = int(input("Unidades: "))
            costo = float(input("Costo: "))
            registrar_articulo(almacen, articulo, unidades, costo)
        elif opcion == "3":
            articulo = input("Artículo a despachar: ")
            unidades = int(input("Unidades despachadas: "))
            despachar_articulo(almacen, articulo, unidades)
        elif opcion == "4":
            terminal.print("[bold green]Cerrando el programa...[/bold green]")
            break
        else:
            terminal.print("[red]Opción inválida.[/red]")