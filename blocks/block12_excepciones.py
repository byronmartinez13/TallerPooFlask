"""
Block 12 - Exceptions.
 1. Captura el ValueError al convertir input del usuario a int.
 2. Lista predefinida, usuario ingresa índice a acceder. Captura IndexError.
 3. Maneja ValueError y ZeroDivisionError en división (con validación en línea).
 4. PRÁCTICA IA:.
"""

from core.screen import dibujar, cinput, WIDTH
from utils.input_helper import read_divisor_validado, read_integer_validado

# ==================== EJERCICIO 1 ====================

def exercise_1():
    dibujar("=" * (WIDTH - 4))
    dibujar("CAPTURAR VALUE ERROR".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar("Intente ingresar un número entero.")
    dibujar("   Si ingresa letras, se capturará el error.")
    dibujar("")

    try:
        valor = int(cinput(" Ingrese un número entero: "))
        dibujar("")
        dibujar(f" Número ingresado: {valor}")

    except ValueError:
        dibujar("")
        dibujar("Error: debe ingresar un número entero.")
        dibujar("   (Se capturó ValueError)")


# ==================== EJERCICIO 2 ====================

def exercise_2():
    dibujar("=" * (WIDTH - 4))
    dibujar("CAPTURAR INDEX ERROR".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    # Lista predefinida
    lista = [10, 20, 30, 40, 50]

    dibujar(" Lista predefinida:")
    dibujar(f"  {lista}")
    dibujar("")
    dibujar(
        f"  • La lista tiene {len(lista)} elementos (índices 0 al {len(lista)-1})")
    dibujar("")
    dibujar(" Ingrese un índice para acceder a un elemento:")
    dibujar("   (Ejemplo: 0 para el primer elemento, -1 para el último)")
    dibujar("")

    try:
        indice = int(cinput(" Ingrese el índice: "))
        elemento = lista[indice]
        dibujar("")
        dibujar(f" Elemento en el índice {indice}: {elemento}")

    except ValueError:
        dibujar("")
        dibujar(" Error: debe ingresar un número entero válido.")
        dibujar("   (Se capturó ValueError)")

    except IndexError:
        dibujar("")
        dibujar(" Error: el índice está fuera del rango de la lista.")
        dibujar(f"   La lista tiene índices del 0 al {len(lista)-1}")
        dibujar("   (Se capturó IndexError)")


# ==================== EJERCICIO 3 (MEJORADO) ====================

def exercise_3():
    dibujar("=" * (WIDTH - 4))
    dibujar("CAPTURAR ValueError Y ZeroDivisionErroR ".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar(" Ingrese dos números para dividir.")

    # Usar validación en línea para ambos números
    numero1 = read_integer_validado(" Ingrese el primer número: ")
    numero2 = read_divisor_validado(" Ingrese el número divisor: ")

    resultado = numero1 / numero2

    dibujar("")
    dibujar(f" Resultado de {numero1} ÷ {numero2} = {resultado}")


# ==================== EJERCICIO 4 - PRÁCTICA IA ====================

def exercise_4():
    dibujar("=" * (WIDTH - 4))
    dibujar("PRACTICA IA - CAPTURAR ValueError (FLOAT)".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar(" Intente ingresar un número decimal.")
    dibujar("   Si ingresa letras, se capturará el error.")
    dibujar("   (Ejemplo válido: 3.14, 25.5, 100)")
    dibujar("")

    try:
        valor = float(cinput(" Ingrese un número decimal: "))
        dibujar("")
        dibujar(f" Número ingresado: {valor}")
        dibujar(f"  Tipo de dato: {type(valor).__name__}")

    except ValueError:
        dibujar("")
        dibujar(" Error: debe ingresar un número decimal.")
        dibujar("   Use punto para separar decimales (ej: 3.14)")
        dibujar("   (Se capturó ValueError)")


# ==================== FUNCIÓN PRINCIPAL ====================

def run_exercise(option):
    """
    Ejecuta el ejercicio seleccionado.

    Args:
        option (str): Opción seleccionada ('1', '2', '3', '4')
    """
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
