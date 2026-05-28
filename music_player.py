#Librerias
import os
import sys
import platform
import msvcrt
import eyed3
import pyglet
from colorama import Back, Fore, Style, init

def datos():
    print("-------------Practica #12-------------")
    print("-------------Aqui comienza la practica-------------\n")

# Aqui comienza la practica
datos()
init()

cancion = None

def listar_archivos(carpeta):
    archivos = []
    for nombre_archivo in os.listdir(carpeta):
        ruta_completa = os.path.join(carpeta, nombre_archivo)
        if os.path.isfile(ruta_completa) and nombre_archivo.endswith(".mp3"):
            archivos.append(ruta_completa)
    return archivos

def listar_por_nombres(archivos, seleccion=None):
    for i, archivo in enumerate(archivos):
        cancion = eyed3.load(archivo)

        if seleccion is not None and i + 1 == seleccion:
            print("> %s" % os.path.basename(archivo))
        else:
            print("  %s" % os.path.basename(archivo))

        if cancion.tag:
            artista = cancion.tag.artist or "Desconocido"
            titulo = cancion.tag.title or "Sin título"
            album = cancion.tag.album or "Desconocido"
            pista = cancion.tag.track_num[0] if cancion.tag.track_num else "N/A"
        else:
            artista = "Desconocido"
            titulo = "Sin título"
            album = "Desconocido"
            pista = "N/A"

        print(f"    Artista: {artista}")
        print(f"    Título: {titulo}")
        print(f"    Álbum: {album}")
        print(f"    Número de Pista: {pista}")
        print("--------------------")

def listar_por_columnas(archivos):
    max_nombre = max_artista = max_album = max_pista = 0

    for archivo in archivos:
        cancion = eyed3.load(archivo)

        if cancion.tag:
            nombre = cancion.tag.title or "Sin título"
            artista = cancion.tag.artist or "Desconocido"
            album = cancion.tag.album or "Desconocido"
            pista = str(cancion.tag.track_num[0]) if cancion.tag.track_num else "N/A"
        else:
            nombre = "Sin título"
            artista = "Desconocido"
            album = "Desconocido"
            pista = "N/A"

        max_nombre = max(max_nombre, len(nombre))
        max_artista = max(max_artista, len(artista))
        max_album = max(max_album, len(album))
        max_pista = max(max_pista, len(pista))

    print(
        "Nombre".ljust(max_nombre),
        "Artista".ljust(max_artista),
        "Álbum".ljust(max_album),
        "Pista".ljust(max_pista)
    )

    print("-" * (max_nombre + max_artista + max_album + max_pista + 12))

    for archivo in archivos:
        cancion = eyed3.load(archivo)

        if cancion.tag:
            nombre = cancion.tag.title or "Sin título"
            artista = cancion.tag.artist or "Desconocido"
            album = cancion.tag.album or "Desconocido"
            pista = str(cancion.tag.track_num[0]) if cancion.tag.track_num else "N/A"
        else:
            nombre = "Sin título"
            artista = "Desconocido"
            album = "Desconocido"
            pista = "N/A"

        print(
            nombre.ljust(max_nombre),
            artista.ljust(max_artista),
            album.ljust(max_album),
            pista.ljust(max_pista)
        )
        
def cambiar_metadatos(carpeta):
    global cancion
    archivos = listar_archivos(carpeta)
    seleccion = 1
    while True:
        limpiar_pantalla()
        listar_por_nombres(archivos, seleccion)
        print("Seleccione la canción que desea cambiar los metadatos")
        key = ord(msvcrt.getch())
        if key == 224:
            key = ord(msvcrt.getch())
        if key == 72:  
            seleccion = max(seleccion - 1, 1)
        elif key == 80:  
            seleccion = min(seleccion + 1, len(archivos))
        elif key == 13:
            break
    try:
        cancion = eyed3.load(archivos[seleccion - 1])
        print("Seleccionó la canción: %s" % cancion.tag.title)
        opciones = ["Artista", "Título", "Número de pista", "Álbum", "Salir"]
        seleccion = 0
        while True:
            limpiar_pantalla()
            print("¿Qué metadato desea cambiar?")
            for i, opcion in enumerate(opciones):
                if i == seleccion:
                    print("> %s" % opcion)
                else:
                    print("  %s" % opcion)
            key = ord(msvcrt.getch())
            if key == 224:
                key = ord(msvcrt.getch())
                if key == 72:  
                    seleccion = max(seleccion - 1, 0)
                elif key == 80:  
                    seleccion = min(seleccion + 1, len(opciones) - 1)
                elif key == 27:  
                    break
            elif key == 13:
                opcion = opciones[seleccion]
                if opcion == "Artista":
                    nuevo_artista = input("Nuevo artista: ")
                    cancion.tag.artist = nuevo_artista
                elif opcion == "Título":
                    nuevo_titulo = input("Nuevo título: ")
                    cancion.tag.title = nuevo_titulo
                elif opcion == "Número de pista":
                    nuevo_pista = input("Nuevo número de pista: ")
                    cancion.tag.track_num = (int(nuevo_pista), cancion.tag.track_num[1])
                elif opcion == "Álbum":
                    nuevo_album = input("Nuevo álbum: ")
                    cancion.tag.album = nuevo_album
                elif opcion == "Salir":
                    break
                cancion.tag.save()  
                limpiar_pantalla()
        print("¡Metadato actualizado con éxito!")
        input("Presiona Enter para regresar al menú")
        limpiar_pantalla()
    except Exception as e:
        print("Error al cargar la canción:", str(e))
        input("Presiona Enter para regresar al menú")
        limpiar_pantalla()
        
def limpiar_pantalla():
    if platform.system() == "Windows":
        os.system("cls")
    else:
        os.system("clear")
        
def reproducir_cancion(carpeta):
    global cancion
    archivos = listar_archivos(carpeta)
    seleccion = 1
    player = pyglet.media.Player()
    while True:
        limpiar_pantalla()
        listar_por_nombres(archivos, seleccion)
        print(Fore.BLACK + Back.CYAN + "Seleccione la canción que desea reproducir utiliza las flechas para moverte y enter para entrar a las opciones" + Style.RESET_ALL)
        key = ord(msvcrt.getch())
        if key == 224:
            key = ord(msvcrt.getch())
            if key == 72:  
                seleccion = max(seleccion - 1, 1)
            elif key == 80:  
                seleccion = min(seleccion + 1, len(archivos))
        elif key == 13:
            break
    cancion = eyed3.load(archivos[seleccion - 1])

    if cancion.tag and cancion.tag.title:
        titulo = cancion.tag.title
    else:
        titulo = os.path.basename(archivos[seleccion - 1])
    print("Reproduciendo la canción: %s" % titulo)
    archivo_cancion = pyglet.media.load(archivos[seleccion - 1])
    player.queue(archivo_cancion)
    player.play()
    print("Controles de reproducción:")
    print("P - Pausar")
    print("R - Reanudar")
    print("D - Volver al menú principal")
    print("C - Cambiar de canción")
    print("Duración de la canción: %.2f segundos" % archivo_cancion.duration) 
    while True:
        key = ord(msvcrt.getch())
        if key == ord('p') or key == ord('P'): 
            player.pause()
            print("Reproducción pausada.")
        elif key == ord('r') or key == ord('R'): 
            player.play()
            print("Reproducción reanudada.")
        elif key == ord("d") or key == ord("D"):  
            player.pause()
            menu(opciones)
            break
        elif key == ord("c") or key == ord("C"):  
            player.next_source()
            print("Cambiando de canción.")
            while True:
                limpiar_pantalla()
                listar_por_nombres(archivos, seleccion)
                print(Fore.BLACK + Back.CYAN + "Seleccione la canción que desea reproducir utiliza las flechas para moverte y enter para entrar a las opciones" + Style.RESET_ALL)
                print("Controles de reproducción:")
                print("P - Pausar")
                print("R - Reanudar")
                print("D - Volver al menú principal")
                print("C - Cambiar de canción")
                key = ord(msvcrt.getch())
                if key == 224:
                    key = ord(msvcrt.getch())
                    if key == 72:  
                        seleccion = max(seleccion - 1, 1)
                    elif key == 80: 
                        seleccion = min(seleccion + 1, len(archivos))
                    elif key == ord("f") or key == ord("F"):
                        menu(opciones)
                elif key == 13:
                    break
            cancion = eyed3.load(archivos[seleccion - 1])
            if cancion.tag and cancion.tag.title:
                titulo = cancion.tag.title
            else:
                titulo = os.path.basename(archivos[seleccion - 1])
            print("Reproduciendo la canción: %s" % titulo)
            archivo_cancion = pyglet.media.load(archivos[seleccion - 1])
            player.queue(archivo_cancion)
            player.play()
carpeta = input(Fore.WHITE + Back.BLUE + "Ingrese la ruta de la carpeta que desea explorar: " + Style.RESET_ALL)
def opc1():
    archivos = listar_archivos(carpeta)
    listar_por_nombres(archivos)

def opc2():
    archivos = listar_archivos(carpeta)
    listar_por_columnas(archivos)

def opc3():
    cambiar_metadatos(carpeta)

def opc4():
    reproducir_cancion(carpeta)

def menu(opciones):
    posicion = 0
    while True:
        limpiar_pantalla()
        print(Fore.WHITE + Back.BLUE + "Hola Bienvenido" + Style.RESET_ALL)
        print(Fore.BLACK + Back.CYAN + "Para seleccionar cualquiera de nuestras opciones utiliza las flechas para moverte y enter para entrar a las opciones" + Style.RESET_ALL)
        for i, opcion in enumerate(opciones):
            if i == posicion:
                print(Back.GREEN + Fore.BLACK + opcion[0] + Style.RESET_ALL)
            else:
                print(opcion[0])
        tecla = msvcrt.getch()
        if tecla == b"H" and posicion > 0:
            posicion -= 1
        elif tecla == b"P" and posicion < len(opciones) - 1:
            posicion += 1
        elif tecla == b"\r":
            opciones[posicion][1]()
            print("\nPresiona cualquier tecla para regresar al menú")
            msvcrt.getch()
        elif tecla == b" ":
            print("\nHas seleccionado la opción '%s'" % opciones[posicion][0])
            opciones[posicion][1]()
            break
        
opciones = [
    ("Leer Por nombre", opc1),
    ("Leer Por Columnas", opc2),
    ("Modificar Metadatos", opc3),
    ("Reproducir Canción", opc4),
    ("Salir", sys.exit),
]

menu(opciones)
