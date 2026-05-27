"""
Block 5 - Condicionales
 1. Programa que determine si un número ingresado es par o impar.
 2. Asigna calificación letra (A,B,C,D) según nota numérica (0-100).
 3. Sistema de login: usuario=="admin" y password=="123" → "Bienvenido"; si no → "Acceso denegado".
"""

from utils.input_helper import read_integer, read_float
from core.screen import dibujar, cinput, WIDTH
from utils.input_helper import validar_nota, read_nota



def exercise_1():
    
    dibujar("=" * (WIDTH - 4))
    dibujar("PAR O IMPAR".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    number = read_integer(" Ingrese un número: ")
    dibujar("")

    if number % 2 == 0:
        dibujar(f"✓ El número {number} es PAR.")
    else:
        dibujar(f"✓ El número {number} es IMPAR.")


def exercise_2():
    
    dibujar("=" * (WIDTH - 4))
    dibujar("SISTEMA DE CALIFICACIONES".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar(" Rango de calificaciones:")
    dibujar("  • A: 90 - 100")
    dibujar("  • B: 80 - 89")
    dibujar("  • C: 70 - 79")
    dibujar("  • D: 0 - 69")
    
    dibujar("")

    # Usar la nueva función con validación entre 0 y 100
    grade = read_nota(" Ingrese la calificación (0-100): ")
    dibujar("")

    if grade >= 90:
        letter = "A"
    elif grade >= 80:
        letter = "B"
    elif grade >= 70:
        letter = "C"
    else:
        letter = "D"

    dibujar(f" Calificación: {letter}")



def exercise_3():
    dibujar("=" * (WIDTH - 4))
    dibujar("🔐 SISTEMA DE LOGIN".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar(" Credenciales válidas:")
    dibujar("  • Usuario: admin")
    dibujar("  • Contraseña: 123")
    dibujar("")

    username = cinput(" Ingrese el usuario: ")
    password = cinput(" Ingrese la contraseña: ")
    dibujar("")

    if username == "admin" and password == "123":
        dibujar("✓ BIENVENIDO al sistema.")
    else:
        dibujar("✗ ACCESO DENEGADO.")
        dibujar("  Usuario o contraseña incorrectos.")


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
