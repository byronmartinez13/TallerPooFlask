"""
Block 2 - Variables and Data Types.
 1. Declara una variable de cada tipo simple y complejo e imprímelas.
 2. Crea una lista con 5 elementos. Imprime el primero, el último y lista[1:4].
 3. Crea una clase con un método que declare un str, una list y un dict.
"""

from core.screen import dibujar, WIDTH


def exercise_1():
    """
    Declarar variables de distintos tipos.
    """
    dibujar("=" * (WIDTH - 4))
    dibujar("VARIABLES DECLARADAS".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    integer_number = 10
    decimal_number = 3.14
    text = "Hola Python"
    is_active = True
    empty_value = None

    numbers_list = [1, 2, 3, 4]
    numbers_tuple = (5, 6, 7)
    person_dictionary = {"name": "Ana", "age": 25}
    unique_numbers = {1, 2, 3}

    dibujar(" Variables Simples:")
    dibujar(f"  • Entero (int): {integer_number}")
    dibujar(f"  • Decimal (float): {decimal_number}")
    dibujar(f"  • Texto (str): '{text}'")
    dibujar(f"  • Booleano (bool): {is_active}")
    dibujar(f"  • Nulo (None): {empty_value}")
    dibujar("")

    dibujar(" Variables Complejas:")
    dibujar(f"  • Lista: {numbers_list}")
    dibujar(f"  • Tupla: {numbers_tuple}")
    dibujar(f"  • Diccionario: {person_dictionary}")
    dibujar(f"  • Conjunto (set): {unique_numbers}")


def exercise_2():
    """
    Acceder a elementos de una lista.
    Mostrar la lista original y luego los resultados.
    """
    dibujar("=" * (WIDTH - 4))
    dibujar("VTRABAJANDO CON LISTAS".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    # Mostrar la lista original
    numbers = [10, 20, 30, 40, 50]
    dibujar(f" Lista: {numbers}")
    dibujar("")

    dibujar(" Resultados:")
    dibujar(f"  • Primer elemento (lista[0]): {numbers[0]}")
    dibujar(f"  • Último elemento (lista[-1]): {numbers[-1]}")
    dibujar(f"  • lista [1:4]: {numbers[1:4]}")
    dibujar("")



def exercise_3():
    """
    Demostrar tipos de datos usando una clase.
    Mostrar el string, lista y diccionario originales.
    """
    dibujar("=" * (WIDTH - 4))
    dibujar("CLASE CON TIPOS DE DATOS".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    # Datos originales (los que usa DataDemo)
    texto = "Python"
    lista_lenguajes = ["Python", "Java", "C++"]
    diccionario = {"name": "Luis", "age": 20}

    dibujar(f"  • String: '{texto}'")
    dibujar(f"  • Lista: {lista_lenguajes}")
    dibujar(f"  • Diccionario: {diccionario}")
    dibujar("")

    dibujar(" Resultados obtenidos:")
    dibujar(f"  • Primer carácter del string: '{texto[0]}'")
    dibujar(f"  • Último elemento de la lista: '{lista_lenguajes[-1]}'")
    dibujar(
        f"  • El valor de la clave 'name' es: '{diccionario['name']}'")
    dibujar("")


def run_exercise(option):
    """
    Ejecuta el ejercicio seleccionado.

    Args:
        option (str): Opción seleccionada.
    """

    exercises = {"1": exercise_1, "2": exercise_2, "3": exercise_3}

    selected_exercise = exercises.get(option)

    if selected_exercise:
        selected_exercise()
    else:
        dibujar("Ejercicio no válido.")
