import os
import time

# --- CONFIGURACIÓN DE COLORES ---
AZUL = "\033[34m"
AMARILLO = "\033[33m"
ROJO = "\033[31m"
BLANCO = "\033[37m"
RESET = "\033[0m"

# Elige aquí el color del marco: AZUL o AMARILLO
COLOR_MARCO = AZUL

# --- CARACTERES DE DOBLE LÍNEA ---
WIDTH = 65
TL, TR = "╔", "╗"
BL, BR = "╚", "╝"
HZ, VT = "═", "║"
TJ, TD = "╠", "╣"

_current_y = 5


def limpiar():
    os.system("cls" if os.name == "nt" else "clear")


def reset_y(start=5):
    global _current_y
    _current_y = start


def gotoxy(x, y):
    print(f"\033[{y};{x}H", end="")


def center_x(ancho):
    try:
        columns = os.get_terminal_size().columns
    except OSError:
        columns = 80
    return (columns - ancho) // 2


def titulo(texto):
    global _current_y
    limpiar()
    x = center_x(WIDTH + 2)

    # Techo
    gotoxy(x, 2)
    print(f"{COLOR_MARCO}{TL}{HZ * WIDTH}{TR}{RESET}")

    # Texto Título (Centrado Real)
    gotoxy(x, 3)
    # Centramos el texto dentro del espacio WIDTH disponible
    texto_centrado = texto.center(WIDTH)
    print(f"{COLOR_MARCO}{VT}{RESET}{BLANCO}{texto_centrado}{RESET}{COLOR_MARCO}{VT}{RESET}")

    # Línea divisoria
    gotoxy(x, 4)
    print(f"{COLOR_MARCO}{TJ}{HZ * WIDTH}{TD}{RESET}")
    reset_y(5)


def dibujar(texto, y=None):
    global _current_y
    if y is None:
        y = _current_y

    x = center_x(WIDTH + 2)
    max_ancho = WIDTH - 2

    # Lógica multilínea para textos largos
    lineas = [texto[i:i + max_ancho] for i in range(0, len(texto), max_ancho)]
    if not lineas:
        lineas = [""]

    for linea in lineas:
        gotoxy(x, y)
        contenido = linea.ljust(WIDTH)
        print(
            f"{COLOR_MARCO}{VT}{RESET}{BLANCO}{contenido}{RESET}{COLOR_MARCO}{VT}{RESET}")
        y += 1

    _current_y = y


def dibujarMenu(key, value, y=None):
    """Dibuja una opción de menú con el estilo de doble línea."""
    global _current_y
    if y is None:
        y = _current_y

    x = center_x(WIDTH + 2)
    # Formateamos la opción: " 1. Nombre de la opción"
    texto_opcion = f" {key:>2}. {value}"
    contenido = texto_opcion.ljust(WIDTH)

    gotoxy(x, y)
    print(f"{COLOR_MARCO}{VT}{RESET}{BLANCO}{contenido}{RESET}{COLOR_MARCO}{VT}{RESET}")
    _current_y = y + 1

# Asegúrate de que esta función también esté para evitar otros errores


def _borrar_linea():
    """Limpia la línea anterior en la consola."""
    print("\033[1A\033[2K", end="", flush=True)


def fin_menu(y=None):
    global _current_y
    if y is None:
        y = _current_y

    x = center_x(WIDTH + 2)
    gotoxy(x, y)
    print(f"{COLOR_MARCO}{BL}{HZ * WIDTH}{BR}{RESET}")
    _current_y = y + 1


def _borrar_linea():
    print("\033[1A\033[2K", end="", flush=True)


def cinput(prompt=""):
    x = center_x(WIDTH + 2)
    # Mostramos el prompt con color para que resalte
    print(f"\033[{x}G{COLOR_MARCO}➤ {BLANCO}{prompt}", end="", flush=True)
    return input()


def _cinput_con_error(prompt, validar, error_msg):
    x = center_x(WIDTH + 2)
    while True:
        print(f"\033[{x}G{COLOR_MARCO}➤ {BLANCO}{prompt}", end="", flush=True)
        valor = input()
        try:
            return validar(valor)
        except (ValueError, KeyError):
            _borrar_linea()
            # Aquí usamos ROJO que ahora sí está definido
            print(f"\033[{x}G{ROJO}⚠ {error_msg}{RESET}", flush=True)
            time.sleep(1.2)
            _borrar_linea()


def pausa():
    x = center_x(WIDTH + 2)
    # Símbolo decorativo para la pausa
    print(f"\033[{x}G{COLOR_MARCO}◆ {BLANCO}Presione Enter para continuar...{RESET}",
          end="", flush=True)
    input()
