"""
Block 4 - Entrada y Salida.
 1. Solicita nombre y edad; muestra un mensaje personalizado con f-string.
 2. Lee dos números, calcúla su suma y promedio, e imprímelos.
 3. Sin convertir el input, imprime el resultado de número + "5". ¿Qué pasa?
"""

from utils.input_helper import read_integer, read_float, read_name
from core.screen import dibujar, cinput, WIDTH


def exercise_1():

    dibujar("=" * (WIDTH - 4))
    dibujar("SALUDO PERSONALIZADO".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    name = read_name(" Ingrese su nombre: ")

    age = read_integer(" Ingrese su edad: ")

    dibujar(f"Hola {name}, tienes {age} años.")


def exercise_2():

    dibujar("=" * (WIDTH - 4))
    dibujar("SUMA Y PROMEDIO DE DOS NUMEROS".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    number_1 = read_float(" Ingrese el primer número: ")

    number_2 = read_float(" Ingrese el segundo número: ")

    total = number_1 + number_2

    average = total / 2

    dibujar("")
    dibujar(f"Suma: {total}")
    dibujar(f"Promedio: {average}")


def exercise_3():
    dibujar("=" * (WIDTH - 4))
    dibujar("CONCATENACIÓN".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    dibujar("Concatenar el número ingresado + 5")
    dibujar("")
    number = cinput(" Ingrese un número: ")

    result = number + "5"
    dibujar("")
    dibujar(f"Resultado: {result}")


def run_exercise(option):
    exercises = {"1": exercise_1, "2": exercise_2, "3": exercise_3}

    selected_exercise = exercises.get(option)

    if selected_exercise:
        selected_exercise()

    else:
        print("Ejercicio no válido.")
