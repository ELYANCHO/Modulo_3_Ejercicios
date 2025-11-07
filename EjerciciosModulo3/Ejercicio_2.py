from typing import Tuple,Dict
from rich.console import Console
from rich.table import Table

def generar_ficha(usuario:str,años:int,*intereses:str,**plataformas:str)->str:
    """
    Construye una ficha de persona con datos básicos, intereses y plataformas digitales.

    Args:
        usuario (str): Nombre de la persona
        años (int): Años de la persona
        *intereses (str): Conjunto de intereses
        **plataformas (str): Plataformas digitales con sus identificadores

    Returns:
        str: Ficha de la persona
    """

    cuadro =Table(
        title=f"🧑 Ficha de {usuario}",
        show_header=True, #encabezado
        header_style="bold magenta" #Color
    )

    #columnas principales
    cuadro.add_column("Atributo",justify="left",style="cyan",no_wrap=True)
    cuadro.add_column("Detalle",style="white")

    #Información básica
    cuadro.add_row("Usuario",usuario)
    cuadro.add_row("Años",str(años))

    cuadro.add_row("Intereses", ", ".join(intereses) if intereses else "Sin registrar")

    if plataformas:
        enlaces="\n".join(f"{plataforma}:{identificador}"for plataforma,identificador in plataformas.items())
        cuadro.add_row("Plataformas Digitales",enlaces)

    else:
        cuadro.add_row("Plataformas Digitales","Sin agregar")


    pantalla=Console()
    pantalla.print(cuadro)

    ficha_resumen=(
        f"Ficha de {usuario}\n"
        f"Años: {años}\n"
        f"Intereses:{', '.join(intereses)if intereses else "Sin registrar"}\n"
        f"Plataformas:{', '.join(plataformas.keys()) if plataformas else "Sin agregar"}"
    )

    return ficha_resumen

def obtener_informacion()->Tuple[str,int,Tuple[str, ...],Dict[str,str]]:
    """
    Obtiene del usuario sus datos personales, intereses y plataformas digitales

    Returns:Tuple[str,int,Tuple[str, ...]Dict[str,str]]:
    Retorna usuario, años, tupla de intereses y diccionario de plataformas.
    """

    usuario=input("🧑  Escribe tu nombre: ").strip()
    años=int(input("📅  Escribe tu edad: "))
    intereses_texto=input("⭐  Escribe tus intereses separados por comas (o deja vacío): ").strip()

    intereses=tuple(i.strip() for i in intereses_texto.split(",") if i.strip()) if intereses_texto else()

    plataformas:Dict[str, str]={}
    print("\n 💻 Agrega tus plataformas digitales (deja el nombre vacío para finalizar): ")

    while True:
        plataforma =input("Nombre de la plataforma: ").strip().lower()
        if not plataforma:#si esta vacío el bucle termina
            break
        identificador = input(f"Identificador en {plataforma}: ").strip()
        plataformas[plataforma]=identificador

    return usuario,años,intereses,plataformas

if __name__=="__main__":
    pantalla=Console()

    pantalla.print("[bold green]🎨 Bienvenido al creador de Fichas 🎨[/bold green]\n")

    usuario,años,intereses,plataformas=obtener_informacion()

    pantalla.print("\n[bold yellow]📝 Ficha Creada: [/bold yellow]\n")
    generar_ficha(usuario,años,*intereses,**plataformas)