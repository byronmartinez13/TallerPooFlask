"""
Block 15 - Funciones de orden superior.
1. Usa map() para incrementar en 1 cada elemento de [2,4,6].
 ✓ [3, 5, 7]
 2. Usa filter() para obtener los mayores a 3 de [1,2,3,4,5].
 ✓ [4, 5]
 3. Usa reduce() para multiplicar todos los elementos de [1,2,3,4].
 ✓ 24
"""

from functools import reduce
from core.screen import dibujar,WIDTH


def exercise_1():
    dibujar("=" * (WIDTH - 4))
    dibujar("INCREMENTAR +1 A ELEMENTOS USANDO map().".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    numbers = [2, 4, 6]
    dibujar(f"lista: {numbers}")

    result = list(map(lambda number: number + 1, numbers))

    dibujar(f"Resultado: {result}")


def exercise_2():
    dibujar("=" * (WIDTH - 4))
    dibujar("FILTRAR MAYORES A 3 USANDO filter().".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    numbers = [1, 2, 3, 4, 5]
    dibujar(f"Lista: {numbers}")

    result = list(filter(lambda number: number > 3, numbers))

    dibujar(f"Resultado: {result}")


def exercise_3():
    dibujar("=" * (WIDTH - 4))
    dibujar("MULTIPLICAR ELEMENTOS USANDO reduce().".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    numbers = [1, 2, 3, 4]
    dibujar(f"{numbers}")
    result = reduce(lambda total, number: total * number, numbers)

    dibujar(f"Resultado: {result}")


def exercice_4():
    dibujar("=" * (WIDTH - 4))
    dibujar("CALCULAR EL CUADRADO DE LOS NUMEROS DE UNA LISTA USANDO map().".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    numbers = [2, 4, 6]
    dibujar(f"Lista: {numbers}")

    result = list(map(lambda number: number ** 2, numbers))

    dibujar(f"Resultado: {result}")


def run_exercise(option):

    exercises = {"1": exercise_1, "2": exercise_2,
                 "3": exercise_3, "4": exercice_4}

    selected_exercise = exercises.get(option)

    if selected_exercise:
        selected_exercise()

    else:
        print("Ejercicio no válido.")
