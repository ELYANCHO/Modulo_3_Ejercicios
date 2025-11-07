from rich.console import Console
from rich.table import Table

terminal =Console()

archivo_notas="Notas.txt"

def añadir_nota(nota:str)->None:
    """
    Añade una nota en el archivo de texto

    Args:
        nota (str): Texto de la nota a guardar
    """

    with open (archivo_notas, "a", encoding="utf-8") as fichero:
        fichero.write(nota + "\n")
    terminal.print(f"[green]✅ Nota añadida: [/green]{nota}")

def cargar_notas()->list[str]:
    """
    Lee todas las notas del archivo y las devuelve como lista
    Returns:
        list[str]: Lista de notas
    """

    try:
        with open (archivo_notas,"r",encoding="utf-8") as fichero:
            notas =[linea.strip() for linea in fichero.readlines() if linea.strip()]
        return notas
    except FileNotFoundError:
        terminal.print("[yellow]⚠️ No se encontró el archivo de notas. Se generará uno nuevo[/yellow] ")
        with open (archivo_notas, "w",encoding="utf-8") as fichero:
            pass
        return []

def mostrar_notas()->None:
    """
    Muestra las notas guardadas
    """

    notas = cargar_notas()

    if not notas:
        terminal.print("[cyan]📋 No hay notas guardadas todavía.[/cyan]")
        return

    tabla=Table(
        title="📝 Colección de Notas",
        show_header=True,
        header_style="bold magenta"
    )

    tabla.add_column("N°",justify="center")
    tabla.add_column("Nota",justify="left")

    for numero, nota in enumerate (notas,start =1):
        tabla.add_row(str(numero),nota)

    terminal.print(tabla)

def iniciar()->None:
    """
    Función principal que muestra el menú y gestiona las opciones del usuario
    """

    while True:
         terminal.print("\n[bold cyan]📒 Gestor de Notas 📒 [/bold cyan]" )
         terminal.print("1️⃣ Añadir Nota")
         terminal.print("2️⃣ Ver Notas")
         terminal.print("3️⃣ Salir\n")

         opcion=input("Selecciona una opción (1-3): ")

         if opcion=="1":
             nota =input("Escribe tu nueva nota: ").strip()
             if nota:
                 añadir_nota(nota)
             else:
                 terminal.print("[red]❌ La nota no puede estar vacía.[/red]")

         elif opcion=="2":
             mostrar_notas()

         elif opcion=="3":
             terminal.print("\n[bold green]✔️ Saliendo del gestor de notas...[/bold green]")
             break

         else:
             terminal.print("[red]🚫 Opción no válida, prueba otra vez.[/red]")


if __name__=="__main__":
    iniciar()