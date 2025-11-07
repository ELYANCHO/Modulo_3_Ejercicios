import csv
import json
from rich.console import Console
from rich.table import Table

terminal = Console()


def cargar_csv(ruta_csv: str) -> list:
    """
    Carga los datos de participantes desde un archivo CSV.
    Retorna una lista de diccionarios con los datos.
    """
    participantes = []
    try:
        with open(ruta_csv, "r", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)
            for registro in lector:
                participantes.append(registro)
    except FileNotFoundError:
        terminal.print(f"[red]Error:[/red] No se localizó el archivo {ruta_csv}")
    return participantes


def cargar_json(ruta_json: str) -> list:
    """
    Carga los datos de talleres desde un archivo JSON.
    Retorna una lista de diccionarios.
    """
    try:
        with open(ruta_json, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        terminal.print(f"[red]Error:[/red] No se localizó el archivo {ruta_json}")
        return []


def crear_informe(participantes: list, talleres: list, ruta_destino: str):
    """
    Combina los datos de participantes y talleres para crear un informe.
    Presenta el informe en la terminal con Rich y lo guarda en un archivo TXT.
    """
    # Crear un diccionario donde cada participante tiene una lista de talleres
    vinculacion = {p["id"]: {"nombre": p["nombre"], "talleres": []} for p in participantes}

    # Asignar talleres a cada participante según el JSON
    for taller in talleres:
        for codigo_participante in taller.get("participantes", []):
            if codigo_participante in vinculacion:
                vinculacion[codigo_participante]["talleres"].append(taller["nombre"])

    # Crear cuadro Rich para presentar en terminal
    cuadro = Table(title="📋 Informe de Talleres por Participante")
    cuadro.add_column("Código", justify="center", style="cyan")
    cuadro.add_column("Nombre", style="bold")
    cuadro.add_column("Talleres registrados", style="green")

    # Crear texto del informe
    contenido_informe = "📋 INFORME DE TALLERES POR PARTICIPANTE\n\n"

    for codigo, informacion in vinculacion.items():
        talleres_texto = ", ".join(informacion["talleres"]) if informacion["talleres"] else "Sin talleres"
        cuadro.add_row(codigo, informacion["nombre"], talleres_texto)
        contenido_informe += f"{informacion['nombre']} ({codigo}) → {talleres_texto}\n"

    # Presentar cuadro en terminal
    terminal.print(cuadro)

    # Guardar informe en archivo de texto
    with open(ruta_destino, "w", encoding="utf-8") as archivo:
        archivo.write(contenido_informe)

    terminal.print(
        f"\n[bold green]✔️ Informe creado correctamente en:[/bold green] {ruta_destino}"
    )


# Ejemplo de ejecución directa
if __name__ == "__main__":
    participantes = cargar_csv("participantes.csv")
    talleres = cargar_json("talleres.json")
    crear_informe(participantes, talleres, "informe.txt")