import csv
from rich.console import Console
from rich.table import Table


def procesar_csv(ruta_archivo: str, campo: str) -> dict:
    terminal = Console()
    try:
        with open(ruta_archivo, "r", encoding="utf-8") as documento:
            lector = csv.DictReader(documento)
            datos = []

            for registro in lector:
                if campo not in registro:
                    raise KeyError(f"El campo '{campo}' no existe en el archivo.")
                cantidad = registro[campo].strip()
                if cantidad:  # Evita cantidades vacías
                    datos.append(float(cantidad))

            if not datos:
                raise ValueError(
                    f"El campo '{campo}' no contiene datos numéricos válidos."
                )

            media = sum(datos) / len(datos)
            mayor = max(datos)
            menor = min(datos)

            resumen = {"Media": media, "Mayor": mayor, "Menor": menor}

            # Mostrar cuadro con rich
            cuadro = Table(title=f"📈 Procesamiento del campo '{campo}'")
            cuadro.add_column("Estadística", justify="center")
            cuadro.add_column("Cantidad", justify="center")

            for clave, cantidad in resumen.items():
                cuadro.add_row(clave, f"{cantidad:.2f}")

            terminal.print(cuadro)
            return resumen

    except FileNotFoundError:
        terminal.print(f"🚫 Error: El archivo '{ruta_archivo}' no se localizó.")
        raise
    except KeyError as e:
        terminal.print(f"🚫 Error: {e}")
        raise
    except ValueError as e:
        terminal.print(f"🚫 Error: {e}")
        raise


def presentar_cuadro(resumen: dict, campo: str):
    """Presenta el resumen en formato cuadro usando rich."""
    terminal = Console()
    cuadro = Table(title=f"Procesamiento del campo '{campo}'", show_lines=True)

    cuadro.add_column("Indicador", justify="center", style="cyan", no_wrap=True)
    cuadro.add_column("Cantidad", justify="center", style="magenta")

    for etiqueta, cantidad in resumen.items():
        cuadro.add_row(etiqueta, f"{cantidad:.2f}")

    terminal.print(cuadro)


# === EJEMPLO DE USO ===
if __name__ == "__main__":
    # Suponiendo un archivo alumnos.csv con campos: nombre,edad,puntaje
    procesar_csv("alumnos.csv", "puntaje")