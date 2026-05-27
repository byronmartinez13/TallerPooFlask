"""
Block 9 - Tuples.
 1. Demostrar inmutabilidad de tuplas: usuario intenta modificar.
 2. Unpacking: usuario ingresa elementos separados por comas.
 3. Coordenadas: usuario ingresa pares de números (x,y).
"""

from core.screen import dibujar, cinput, WIDTH
from utils.input_helper import read_elements_list, read_numbers_list, read_coordinate


# ==================== EJERCICIO 1 ====================

def exercise_1():

    dibujar("=" * (WIDTH - 4))
    dibujar("INMUTABILIDAD EN TUPLAS".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    # Tupla predefinida
    tupla_original = (10, 20, 30, 40)

    dibujar(" Tupla original:")
    dibujar(f"  {tupla_original}")
    dibujar("")

    # Pedir al usuario un valor para intentar modificar
    nuevo_valor = read_elements_list(
        " Ingrese un nuevo valor para la posición 0: ")

    dibujar("")
    dibujar(" Intentando modificar la tupla...")
    dibujar("")

    try:
        # Intento de modificación (esto generará error)
        tupla_original[0] = nuevo_valor[0]
    except TypeError as error:
        dibujar(f" ERROR: {error}")
        dibujar("")
        dibujar("  • Las tuplas son estructuras INMUTABLES")
        dibujar("  • Una vez creadas, no se pueden modificar,")
        dibujar("    agregar ni eliminar elementos")


# ==================== EJERCICIO 2 ====================

def exercise_2():

    dibujar("=" * (WIDTH - 4))
    dibujar("UNPACKING".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar(" Ingrese valores separados por comas.")
    dibujar("  (Ejemplo: 100,200,300,400,)")
    dibujar("  El primer y segundo valor se asignan a variables,")
    dibujar("  los demás valores a una lista con *.")
    dibujar("")

    valores = read_elements_list(" Ingrese los valores: ")

    lista_valores = list(valores)

    dibujar("")
    dibujar(f"Lisa creada creada: {lista_valores}")
    dibujar("")

    # Unpacking: primera, *resto, ultima
    if len(lista_valores) >= 2:
        a, b, *resto = lista_valores

        dibujar(" Desempaquetado (unpacking):")
        dibujar(f"  • primera = {a}")
        dibujar(f"  • medio   = {b}")
        dibujar(f"  • ultima  = {resto}")
    else:
        dibujar(" Se necesitan al menos 2 elementos para el unpacking")
        if len(lista_valores) == 1:
            a, = lista_valores
            dibujar(f"  • única variable = {a}")


# ==================== EJERCICIO 3 ====================

def exercise_3():

    dibujar("=" * (WIDTH - 4))
    dibujar("SISTEMA DE COORDENADAS".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar(" Ingrese pares de coordenadas (x,y).")
    dibujar("   Presione Enter sin valores para terminar.")
    dibujar("   (Ejemplo: 10,20 o 3.5,7.8)")
    dibujar("")

    coordenadas = []
    contador = 1

    while True:
        dibujar(f" Coordenada {contador}:")

        # Ahora esto ya viene validado o lanza el error automáticamente
        entrada = read_coordinate("   Ingrese x,y: ")

        # Si el usuario solo dio Enter, salimos
        if entrada == "":
            if not coordenadas:
                dibujar("\n No se ingresaron coordenadas.")
            break

        # Como ya pasó por validate_xy, sabemos que esto NO va a fallar
        partes = entrada.split(",")
        x = float(partes[0].strip())
        y = float(partes[1].strip())

        coordenadas.append((x, y))
        dibujar(f"   Coordenada ({x}, {y}) agregada")
        contador += 1
        dibujar("")

    # Mostrar todas las coordenadas
    if coordenadas:
        dibujar("")
        dibujar("=" * 40)
        dibujar(" COORDENADAS INGRESADAS:")
        dibujar("")

        for i, (x, y) in enumerate(coordenadas, 1):
            dibujar(f"  Coordenada {i}: x = {x}, y = {y}")

        for x, y in coordenadas:
            dibujar(f"  • x = {x:>8} | y = {y:>8}")

    else:
        dibujar("")
        dibujar("No se ingresaron coordenadas.")


# ==================== EJERCICIO 4 - PRÁCTICA IA (VERSIÓN SIMPLE) ====================

def exercise_4():

    # PRÁCTICA IA: Unpacking
    dibujar("=" * (WIDTH - 4))
    dibujar("PRACTICA IA - UNPACKING".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar(" Ingrese una lista de números separados por comas.")
    dibujar("   Se mostrará: primer elemento, elementos del medio y último.")
    dibujar("   (Ejemplo: 10,20,30,40,50)")
    dibujar("")

    valores = read_numbers_list(" Ingrese los números: ")
    tupla_valores = tuple(valores)

    dibujar("")
    dibujar(f"Tupla ingresada: {tupla_valores}")
    dibujar("")

    if len(tupla_valores) >= 2:
        primero, *medio, ultimo = tupla_valores

        dibujar(" Unpacking con *medio:")
        dibujar(f"  • primero = {primero}")
        dibujar(f"  • medio   = {medio}")
        dibujar(f"  • ultimo  = {ultimo}")
        dibujar("")

        if len(tupla_valores) >= 8:
            primero, _, _, ultimo = tupla_valores
            dibujar(f"  • primero = {primero}")
            dibujar(f"  • ultimo  = {ultimo}")
    else:
        dibujar(" Se necesitan al menos 2 elementos")


# ==================== FUNCIÓN PRINCIPAL ====================


def run_exercise(option):

    exercises = {
        "1": exercise_1,
        "2": exercise_2,
        "3": exercise_3,
        "4": exercise_4
    }

    selected_exercise = exercises.get(option)

    if selected_exercise:
        selected_exercise()
    else:
        dibujar("Ejercicio no válido.")
