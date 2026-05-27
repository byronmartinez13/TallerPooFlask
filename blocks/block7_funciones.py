"""
Block 7 - Funciones.
 1. Función que calcule el doble de un número.
 2. Función que sume todos los elementos de una lista con *args.
 3. Función recursiva para calcular el factorial de n.
"""

from core.screen import dibujar, WIDTH
from utils.input_helper import read_positive_int, read_numbers_list, read_any_number


# ==================== FUNCIONES DE LOS EJERCICIOS ====================

def double_number(number):

    return number * 2


def sum_numbers(*numbers):

    return sum(numbers)


def calculate_factorial(number):

    if number == 0:
        return 1
    return number * calculate_factorial(number - 1)



def exercise_1():

    dibujar("=" * (WIDTH - 4))
    dibujar("DOBLE DE UN NUMERO".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar(" Ingrese un número para calcular su doble:")
    dibujar("")

    numero = read_any_number(" Ingrese un número: ")
    resultado = double_number(numero)

    dibujar("")
    dibujar(f" El doble de {numero} es {resultado}")


def exercise_2():

    dibujar("=" * (WIDTH - 4))
    dibujar("SUMA DE MULTIPLES NUMEROS (*ARGS)".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar(" Ingrese los números que desea sumar")
    dibujar(" separados por comas (ej: 10,20,30):")
    dibujar("")

    numeros = read_numbers_list(" Ingrese los números: ")
    resultado = sum_numbers(*numeros)

    dibujar("")
    dibujar(f" Números ingresados: {numeros}")
    dibujar(f" La suma es: {resultado}")


def exercise_3():

    dibujar("=" * (WIDTH - 4))
    dibujar("CALCULAR FACTORIAL".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    numero = read_positive_int(" Ingrese un número entero positivo: ")
    resultado = calculate_factorial(numero)

    dibujar("")
    dibujar(f" El factorial de {numero} es: {resultado}")

    # Mostrar el cálculo paso a paso para números pequeños
    if numero <= 10:
        calculo = " × ".join(str(i) for i in range(numero, 0, -1))
        dibujar(f"  ({calculo} = {resultado})")


# ==================== FUNCIÓN PRINCIPAL ====================

def run_exercise(option):

    exercises = {
        "1": exercise_1,
        "2": exercise_2,
        "3": exercise_3,
    }

    selected_exercise = exercises.get(option)

    if selected_exercise:
        selected_exercise()
    else:
        dibujar("Ejercicio no válido.")
