"""
Block 8 - Lists.
 1. Lista predefinida + el usuario agrega más elementos por comas.
 2. Usuario ingresa números, se calcula suma, mínimo y máximo.
 3. Demostrar diferencia entre referencia y copia.
"""

from core.screen import dibujar, WIDTH
from utils.input_helper import read_numbers_list, read_elements_list


# ==================== FUNCIONES DE VALIDACIÓN ====================


# ==================== EJERCICIO 1 ====================

def exercise_1():

    dibujar("=" * (WIDTH - 4))
    dibujar("LISTA PREDEFINIDA + AGREGAR ELEMENTOS".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    # Lista predefinida
    elements = ["Manzana", "Pera", "Uva", "Sandía"]
    dibujar(" Lista predefinida:")
    dibujar(f"  {elements}")
    dibujar("")

    # Usuario agrega elementos
    dibujar(" Ingrese elementos adicionales separados por comas:")
    dibujar("   (Ejemplo: Fresa,67,Loise)")
    dibujar("")

    nuevos_elementos = read_elements_list(" Elementos a agregar: ")

    # Agregar todos los elementos usando extend
    elements.extend(nuevos_elementos)

    dibujar("")
    dibujar(" Lista actualizada:")
    dibujar(f"  {elements}")
    dibujar("")

    # Ordenar la lista
    elements.sort()
    dibujar(" Lista ordenada alfabéticamente:")
    dibujar(f"  {elements}")


# ==================== EJERCICIO 2 ====================

def exercise_2():

    dibujar("=" * (WIDTH - 4))
    dibujar("ANALISIS DE LISTA DE NUMEROS".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar("Ingrese números separados por comas:")
    dibujar("   (Ejemplo: 5,8,2,10,3)")

    numeros = read_numbers_list(" Ingrese los números: ")

    # Cálculos
    suma = sum(numeros)
    minimo = min(numeros)
    maximo = max(numeros)

    dibujar("")
    dibujar(" Lista ingresada:")
    dibujar(f"  {numeros}")
    dibujar("")
    dibujar(" Resultados:")
    dibujar(f"  • Suma:     {suma}")
    dibujar(f"  • Mínimo:   {minimo}")
    dibujar(f"  • Máximo:   {maximo}")

    # Mostrar números ordenados
    numeros_ordenados = sorted(numeros)
    dibujar(" Números ordenados (menor a mayor):")
    dibujar(f"  {numeros_ordenados}")


# ==================== EJERCICIO 3 ====================

def exercise_3():

    dibujar("=" * (WIDTH - 4))
    dibujar("REFERENCIA vs COPIA EN LISTAS".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    # Lista original
    lista_original = [1, 2, 3]

    # Copia por referencia (apunta al mismo objeto)
    copia_referencia = lista_original

    # Copia real (objeto nuevo)
    copia_real = lista_original.copy()

    dibujar(" Listas:")
    dibujar(f"  • Lista original:     {lista_original}")
    dibujar(f"  • Copia referencia:   {copia_referencia} (mismo objeto)")
    dibujar(f"  • Copia real:         {copia_real} (objeto nuevo)")
    dibujar("")

    # Modificar la copia por referencia
    copia_referencia.append(4)

    dibujar(" Después de hacer copia_referencia.append(4):")
    dibujar(f"  • Lista original:     {lista_original}")
    dibujar(f"  • Copia referencia:   {copia_referencia}")
    dibujar(f"  • Copia real:         {copia_real}")
    dibujar("")


def exercise_4():

    dibujar("=" * (WIDTH - 4))
    dibujar("PRACTICA IA - PROMEDIO".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar("Ingrese números separados por comas:")
    dibujar("   (Ejemplo: 5,8,2,10,3)")

    numeros = read_numbers_list(" Ingrese los números: ")

    # Cálculos
    suma = sum(numeros)
    if len(numeros) > 0:
        prom = suma / len(numeros)
    else:
        prom = 0

    dibujar("")
    dibujar(" Lista ingresada:")
    dibujar(f"  {numeros}")
    dibujar("")
    dibujar(" Resultados:")
    dibujar(f"  • Suma:     {suma}")
    dibujar(f"  • Promedio:  {prom}")

    # Mostrar números ordenados
    numeros_ordenados = sorted(numeros)
    dibujar(" Números ordenados (menor a mayor):")
    dibujar(f"  {numeros_ordenados}")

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
