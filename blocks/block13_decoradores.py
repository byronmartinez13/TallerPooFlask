"""
Block 13 - Decorators.
1. Crea un decorador que imprima "Iniciando..." antes de ejecutar la función.
2. Crea un decorador que verifique que el argumento sea positivo antes de calcular su cuadrado.
3. Analiza: @log def suma(a,b). ¿Qué imprime suma(2,3)?
4.  PRÁCTICA IA: Similar al ejercicio 2 con validación de número positivo.
"""

from core.screen import dibujar, WIDTH
from utils.input_helper import  read_positive_number
from utils.decorators import start_message,log, validate_positive

# ==================== FUNCIONES DECORADAS ====================

@start_message
def show_message():
    dibujar("Función ejecutada.")


@validate_positive
def calculate_square(number):
    dibujar(f"El cuadrado de {number} es: {number ** 2}")
    return number ** 2


@log
def sum_numbers(a, b):
    resultado = a + b
    dibujar(f"Resultado: {resultado}")
    return resultado

# ==================== EJERCICIO 1 ====================

def exercise_1():
    dibujar("=" * (WIDTH - 4))
    dibujar("DECORADOR CON MENSAJE DE INICIO ".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar("Decorador @start_message:")
    dibujar("  • Imprime 'Iniciando...' ")
    dibujar("antes de ejecutar la función")
    dibujar("")
    show_message()


# ==================== EJERCICIO 2 (MEJORADO) ====================

def exercise_2():
    dibujar("=" * (WIDTH - 4))
    dibujar("DECORADOR CON VALIDACIÓN POSITIVA".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar("Decorador @validate_positive:")
    dibujar("  • Verifica que el número sea positivo")
    dibujar(" antes de calcular su cuadrado")
    dibujar("  • Si el número es negativo o cero, muestra un error")
    dibujar("")

    numero = read_positive_number(" Ingrese un número positivo: ")

    dibujar("")
    resultado = calculate_square(numero)


# ==================== EJERCICIO 3 ====================

def exercise_3():
    dibujar("=" * (WIDTH - 4))
    dibujar("ANALISIS CON DECORADOR @LOG".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    resultado = sum_numbers(2, 3)

    dibujar("")
    dibujar("¿Qué imprime suma(2,3)?")
    dibujar("1. El decorador imprime: 'Llamando función..'")
    dibujar(" 2. Luego la función imprime: 'Resultado: 5'")
    dibujar(" 3. La función retorna: 5")


# ==================== EJERCICIO 4 - PRÁCTICA IA ====================

def exercise_4():
    dibujar("=" * (WIDTH - 4))
    dibujar("PRACTICA IA - DECORADOR PARA CUBO".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    # Definir decorador localmente para este ejercicio
    def validate_positive_cube(function):
        def wrapper(number):
            if number <= 0:
                dibujar("Error: El número debe ser positivo.")
                return None
            return function(number)
        return wrapper

    @validate_positive_cube
    def calculate_cube(number):
        dibujar(f"El cubo de {number} es: {number ** 3}")
        return number ** 3

    numero = read_positive_number(" Ingrese un número positivo: ")

    dibujar("")
    resultado = calculate_cube(numero)


# ==================== FUNCIÓN PRINCIPAL ====================

def run_exercise(option):

    exercises = {
        "1": exercise_1,
        "2": exercise_2,
        "3": exercise_3,
        "4": exercise_4,
    }

    selected_exercise = exercises.get(option)

    if selected_exercise:
        selected_exercise()
    else:
        dibujar("Ejercicio no válido.")
