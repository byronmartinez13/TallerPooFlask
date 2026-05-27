"""
Block 1 - Constructor __init__.
 1. Clase Producto con código, nombre, precio. Validación de precio negativo.
    Permitir al usuario crear productos adicionales.
 2. Clase Estudiante con nombre y notas. @classmethod desde_diccionario.
"""

from models.product import Product
from models.student import Student
from core.screen import dibujar, cinput, WIDTH
from utils.input_helper import read_float, read_code, read_name, read_resp


def exercise_1():
    dibujar("=" * 63)
    dibujar("PRODUCTOS CON VALIDACIÓN DE PRECIO".center(WIDTH - 2))
    dibujar("=" * 63)
    dibujar("")

    # Productos predefinidos
    dibujar("Productos predefinidos:")
    dibujar("")

    try:
        producto1 = Product("P001", "Laptop", 900)
        dibujar("  ✓ Producto 1 creado:")
        producto1.show_information()
    except ValueError as e:
        dibujar(f"  ✗ Error: {e}")

    dibujar("")

    try:
        producto2 = Product("P002", "Mouse", 25)
        dibujar("  ✓ Producto 2 creado:")
        producto2.show_information()
    except ValueError as e:
        dibujar(f"  ✗ Error: {e}")

    dibujar("")
    dibujar("-" * 63)
    dibujar("")

    # Producto ingresado por el usuario
    dibujar(" Crear un producto nuevo:")
    dibujar("")

    codigo = read_code("   Ingrese el código: ")
    nombre = cinput("   Ingrese el nombre: ")
    precio = read_float("   Ingrese el precio: ")

    dibujar("")

    try:
        producto3 = Product(codigo, nombre, precio)
        dibujar("   Producto creado exitosamente:")
        producto3.show_information()
    except ValueError as e:
        dibujar(f"  Error: {e}")


def exercise_2():
    dibujar("=" * 63)
    dibujar("ESTUDIANTES Y LISTA DE NOTAS".center(WIDTH - 2))
    dibujar("=" * 63)
    dibujar("")

    # Estudiante con notas predefinidas
    dibujar(" Estudiante 1 (con notas predefinidas):")
    estudiante2 = Student("Clara", [8, 9, 10])
    estudiante2.show_information()

    dibujar("")
    dibujar("-" * 63)
    dibujar("")

    # Estudiante creado desde diccionario con @classmethod
    dibujar(" Estudiante 2 (creado desde diccionario):")
    datos = {"name": "Stephen", "grades": [10, 10, 9, 10]}
    estudiante3 = Student.from_dictionary(datos)
    estudiante3.show_information()

    dibujar("")
    dibujar("-" * 63)
    dibujar("")

    # Estudiante ingresado por el usuario
    dibujar(" Crear un estudiante nuevo:")
    dibujar("")

    nombre = read_name("   Ingrese el nombre del estudiante: ")
    respuesta = read_resp("   ¿Desea ingresar notas? (s/n): ")

    if respuesta.lower() == "s":
        notas_str = cinput(
            "   Ingrese las notas separadas por coma (ej: 7,8,9): ")
        try:
            notas = [float(x.strip()) for x in notas_str.split(",")]
            estudiante4 = Student(nombre, notas)
        except ValueError:
            dibujar("   Error: Las notas deben ser números. Se creará sin notas.")
            estudiante4 = Student(nombre)
    else:
        estudiante4 = Student(nombre)

    dibujar("")
    dibujar("   Estudiante creado:")
    estudiante4.show_information()


def run_exercise(option):
    exercises = {
        "1": exercise_1,
        "2": exercise_2,
    }

    selected_exercise = exercises.get(option)

    if selected_exercise:
        selected_exercise()
    else:
        dibujar("Ejercicio no válido.")
