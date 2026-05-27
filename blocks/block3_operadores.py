"""
Block 3 - Operadores.
 1. Con a=20, b=4 imprime todos los operadores aritméticos y sus resultados.
 2. Crea dos listas idénticas y demuestra que == es True pero is es False.
 3. Evalúa: x = 2 + 1 * 2 % 2 + (2**1)//2 → explica el orden de evaluación.
"""

from core.screen import dibujar, WIDTH


def exercise_1():
    dibujar("=" * (WIDTH - 4))
    dibujar("OPERACIONES ARITMETICAS".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    a = 20
    b = 4

    dibujar(f"a = {a}")
    dibujar(f"b = {b}")
    dibujar("")
    dibujar("Operaciones Aritméticas")
    dibujar(f"Suma: {a + b}")
    dibujar(f"Resta: {a - b}")
    dibujar(f"Multiplicación: {a * b}")
    dibujar(f"División: {a / b}")
    dibujar(f"División entera: {a // b}")
    dibujar(f"Módulo: {a % b}")
    dibujar(f"Potencia: {a**b}")


def exercise_2():
    dibujar("=" * (WIDTH - 4))
    dibujar("LISTAS".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    list_a = [1, 2]
    list_b = [1, 2]
    list_c = list_a

    dibujar(f"Lista a: {list_a}")
    dibujar(f"lista b: {list_b}")
    dibujar("")
    dibujar(f"list_a == list_b: {list_a == list_b}")
    dibujar(f"list_a is list_b: {list_a is list_b}")
    dibujar(f"list_a is list_c: {list_a is list_c}")


def exercise_3():
    dibujar("=" * (WIDTH - 4))
    dibujar("OPERACION COMBINADA".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    result = 2 + 1 * 2 % 2 + (2**1) // 2

    dibujar(f"2 + 1 * 2 % 2 + (2**1) // 2")
    dibujar("")
    dibujar(f"Resultado: {result}")

    dibujar("Orden de evaluación: ")

    dibujar("1. Potencia: 2 ** 1 = 2")

    dibujar("2. Multiplicación: 1 * 2 = 2")

    dibujar("3. Módulo: 2 % 2 = 0")

    dibujar("4. División entera: 2 // 2 = 1")

    dibujar("5. Suma: 2 + 0 + 1 = 3")


def run_exercise(option):
    exercises = {"1": exercise_1, "2": exercise_2, "3": exercise_3}

    selected_exercise = exercises.get(option)

    if selected_exercise:
        selected_exercise()

    else:
        print("Ejercicio no válido.")
