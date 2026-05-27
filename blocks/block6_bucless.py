"""
Block 6 - Loops.
 1. Imprime los números del 1 al 10 con while.
 2. Recorre una lista de frutas con enumerate() e imprime índice y nombre.
 3. Crea lista de cuadrados de pares del 1 al 10 usando list comprehension.
"""

from core.screen import dibujar, WIDTH


def exercise_1():
    dibujar("=" * (WIDTH - 4))
    dibujar("NUMEROS DEL 1 AL 10 CON WHILE".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    counter = 1

    while counter <= 10:
        dibujar(str(counter).center(WIDTH -2))

        counter += 1


def exercise_2():
    dibujar("=" * (WIDTH - 4))
    dibujar("ELEMENTOS DE UNA LISTA".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    fruits = ["Manzana", "Pera", "Uva", "Sandía"]
    dibujar(f"lista de frutas: {fruits}")

    for index, fruit in enumerate(fruits):

        dibujar(f"Índice: {index} | Fruta: {fruit}")


def exercise_3():

    dibujar("=" * (WIDTH - 4))
    dibujar("LISTA CON RANGO (1 AL 11)".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    rango = list(range(1, 11))
    dibujar(f"  {rango}")
    dibujar("")

    # Números pares
    pares = [x for x in range(1, 11) if x % 2 == 0]
    dibujar(" Números pares:")
    dibujar(f"  {pares}")
    dibujar("")

    cuadrados = [x**2 for x in range(1, 11) if x % 2 == 0]

    for num in pares:
        dibujar("Cuadrado:")
        dibujar(f"  • {num} → {num**2}")


def run_exercise(option):
    exercises = {"1": exercise_1, "2": exercise_2, "3": exercise_3}

    selected_exercise = exercises.get(option)

    if selected_exercise:
        selected_exercise()

    else:
        print("Ejercicio no válido.")
