import json
from rich.console import Console
from rich.table import Table
from typing import List, Dict, Optional

terminal = Console()


# === Funciones de Almacenamiento ===
def cargar_coleccion(ruta_archivo: str) -> List[Dict]:
    """
    Carga los datos de la colección desde un archivo JSON.

    Args:
        ruta_archivo (str): Ruta del archivo JSON.
    Returns:
        list[dict]: Lista de ejemplares.
    """
    try:
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def guardar_coleccion(ruta_archivo: str, coleccion: List[Dict]) -> None:
    """
    Guarda el estado actual de la colección en el archivo JSON.

    Args:
        ruta_archivo (str): Ruta del archivo JSON.
        coleccion (list[dict]): Lista de ejemplares actualizada.
    """
    with open(ruta_archivo, "w", encoding="utf-8") as archivo:
        json.dump(coleccion, archivo, indent=4, ensure_ascii=False)


# === Funciones Principales ===
def solicitar_ejemplar(coleccion: List[Dict], codigo_ejemplar: str, nombre_usuario: str) -> bool:
    """
    Marca un ejemplar como solicitado si está disponible.

    Args:
        coleccion (list[dict]): Lista de ejemplares.
        codigo_ejemplar (str): Código del ejemplar.
        nombre_usuario (str): Nombre del usuario que lo solicita.

    Returns:
        bool: True si se solicitó correctamente, False si no está disponible.
    """
    for ejemplar in coleccion:
        if ejemplar["codigo_ejemplar"] == codigo_ejemplar:
            if ejemplar["solicitado_por"] is None:
                ejemplar["solicitado_por"] = nombre_usuario
                return True
            else:
                return False
    return False


def retornar_ejemplar(coleccion: List[Dict], codigo_ejemplar: str) -> bool:
    """
    Marca un ejemplar como retornado (solicitado_por = None).

    Args:
        coleccion (list[dict]): Lista de ejemplares.
        codigo_ejemplar (str): Código del ejemplar.

    Returns:
        bool: True si se retornó, False si no se encontró.
    """
    for ejemplar in coleccion:
        if ejemplar["codigo_ejemplar"] == codigo_ejemplar:
            ejemplar["solicitado_por"] = None
            return True
    return False


def localizar_ejemplar(coleccion: List[Dict], termino: str) -> List[Dict]:
    """
    Localiza ejemplares por coincidencia parcial en el nombre.

    Args:
        coleccion (list[dict]): Lista de ejemplares.
        termino (str): Texto a localizar.

    Returns:
        list[dict]: Ejemplares encontrados.
    """
    resultados = [
        ejemplar for ejemplar in coleccion if termino.lower() in ejemplar["nombre"].lower()
    ]

    tabla = Table(title=f"Resultados de búsqueda para '{termino}'")
    tabla.add_column("Código", justify="center")
    tabla.add_column("Nombre", justify="left")
    tabla.add_column("Solicitado por", justify="center")

    for ejemplar in resultados:
        tabla.add_row(
            ejemplar["codigo_ejemplar"], ejemplar["nombre"], ejemplar["solicitado_por"] or "Disponible"
        )

    terminal.print(tabla)
    return resultados


def mostrar_ejemplares_solicitados(coleccion: List[Dict]) -> List[Dict]:
    """
    Muestra los ejemplares actualmente solicitados.

    Args:
        coleccion (list[dict]): Lista de ejemplares.

    Returns:
        list[dict]: Ejemplares solicitados.
    """
    solicitados = [ejemplar for ejemplar in coleccion if ejemplar["solicitado_por"]]

    tabla = Table(title="📗 Ejemplares Solicitados")
    tabla.add_column("Código", justify="center")
    tabla.add_column("Nombre", justify="left")
    tabla.add_column("Solicitado por", justify="center")

    for ejemplar in solicitados:
        tabla.add_row(ejemplar["codigo_ejemplar"], ejemplar["nombre"], ejemplar["solicitado_por"])

    terminal.print(tabla)
    return solicitados


# === Menú Principal ===
def menu_coleccion(ruta_archivo: str) -> None:
    """
    Menú interactivo de la colección.
    """
    coleccion = cargar_coleccion(ruta_archivo)

    while True:
        terminal.print("\n📚 [bold cyan]Menú de Colección[/bold cyan]")
        terminal.print("1. Solicitar ejemplar")
        terminal.print("2. Retornar ejemplar")
        terminal.print("3. Localizar ejemplar")
        terminal.print("4. Ver ejemplares solicitados")
        terminal.print("5. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            codigo_ejemplar = input("Código del ejemplar: ")
            nombre = input("Nombre del usuario: ")
            if solicitar_ejemplar(coleccion, codigo_ejemplar, nombre):
                terminal.print("[green]✔️ Ejemplar solicitado correctamente.[/green]")
            else:
                terminal.print("[red]🚫 No se pudo solicitar el ejemplar.[/red]")

        elif opcion == "2":
            codigo_ejemplar = input("Código del ejemplar a retornar: ")
            if retornar_ejemplar(coleccion, codigo_ejemplar):
                terminal.print("[green]✔️ Ejemplar retornado correctamente.[/green]")
            else:
                terminal.print("[red]🚫 Ejemplar no encontrado.[/red]")

        elif opcion == "3":
            termino = input("Ingrese nombre o parte del nombre: ")
            localizar_ejemplar(coleccion, termino)

        elif opcion == "4":
            mostrar_ejemplares_solicitados(coleccion)

        elif opcion == "5":
            guardar_coleccion(ruta_archivo, coleccion)
            terminal.print("[yellow]💾 Cambios guardados. Cerrando...[/yellow]")
            break

        else:
            terminal.print("[red]🚫 Opción inválida.[/red]")