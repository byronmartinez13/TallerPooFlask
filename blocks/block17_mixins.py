"""
Block 17 - Mixins.
1. PromedioMixin: Usuario ingresa notas, se calcula promedio.
2. ValidacionMixin: Usuario ingresa email y edad, se validan.
3. ExportarMixin: Usuario ingresa datos de productos, se exportan a JSON y CSV.
4.  PRÁCTICA IA: Similar al ejercicio 3 con diferentes datos (estudiantes).
"""

import os
from core.screen import dibujar, cinput, WIDTH
from utils.input_helper import validar_solo_letras, read_age, read_name, read_email, read_grades, read_price
from models.student import Student
from models.user import User
from models.reports import Report, StudentReport
# ==================== EJERCICIO 1 ====================

def exercise_1():

    dibujar("=" * (WIDTH - 4))
    dibujar("CALCULAR PROMEDIO POR MEDIO DE MIXIN".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar(" Complete los datos del estudiante:")
    dibujar("")

    nombre = read_name(" Ingrese el nombre del estudiante: ")
    notas = read_grades(" Ingrese las notas separadas por comas: ")

    dibujar("")
    dibujar("=" * (WIDTH - 4))
    dibujar(" RESULTADO:")
    dibujar("")

    estudiante = Student(nombre, notas)
    estudiante.show_average()


# ==================== EJERCICIO 2 ====================


def exercise_2():

    dibujar("=" * (WIDTH - 4))
    dibujar("VALIDAR USUARIO POR MEDIO DE MIXIN".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar(" Complete los datos del usuario:")
    dibujar("   • Email: debe contener @ y terminar en .com")
    dibujar("   • Edad: debe ser mayor o igual a 18")
    dibujar("")

    email = read_email(" Ingrese el email: ")
    edad = read_age(" Ingrese la edad: ")

    dibujar("")
    dibujar("=" * (WIDTH - 4))
    dibujar(" RESULTADO DE VALIDACIÓN:")
    dibujar("")

    usuario = User(email, edad)
    usuario.register()


# ==================== EJERCICIO 3 ====================


def exercise_3():
    dibujar("=" * (WIDTH - 4))
    dibujar("EXPORTAR DATOS POR MEDIO DE MIXIN".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar(" Ingrese los productos (mínimo 1, máximo 5)")
    dibujar("   Presione Enter sin nombre para terminar.")
    dibujar("")

    productos = []
    contador = 1

    while len(productos) < 5:
        dibujar(f" Producto {contador}:")

        nombre = cinput("   Ingrese el nombre del producto: ")

        # Salir si está vacío y ya hay al menos un producto
        if nombre.strip() == "":
            if len(productos) > 0:
                break
            else:
                dibujar("   Debe ingresar al menos un producto.")
                continue

        # Validar nombre (solo letras y espacios)
        try:
            nombre_validado = validar_solo_letras(nombre)
        except ValueError as e:
            dibujar(f"  ✗ {e}")
            continue

        precio = read_price(" Ingrese el precio: ")
        categoria = read_name(" Ingrese la categoría: ")

        productos.append({
            "nombre": nombre_validado,
            "precio": precio,
            "categoria": categoria
        })

        dibujar(f"   Producto '{nombre_validado}' agregado.")
        dibujar("")
        contador += 1

    if productos:
        dibujar("=" * (WIDTH - 4))
        reporte = Report(productos)
        reporte.show_products()
        dibujar("")
        dibujar(" EXPORTANDO DATOS:")
        reporte.export_all()
    else:
        dibujar(" No se ingresaron productos.")



# ==================== EJERCICIO 4 - PRÁCTICA IA ====================


def exercise_4():
    dibujar("=" * (WIDTH - 4))
    dibujar("PRACTICA IA - EXPORTAR DATOS DE ESTUCIANTES".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar(" Ingrese los estudiantes (mínimo 1, máximo 5)")
    dibujar(" Presione Enter sin nombre para terminar.")
    dibujar("")

    estudiantes = []
    contador = 1

    while len(estudiantes) < 5:
        dibujar(f" Estudiante {contador}:")

        nombre = cinput("   Ingrese el nombre del estudiante: ")

        # Salir si está vacío y ya hay al menos un estudiante
        if nombre.strip() == "":
            if len(estudiantes) > 0:
                break
            else:
                dibujar("  ⚠️ Debe ingresar al menos un estudiante.")
                continue

        # Validar nombre (solo letras y espacios)
        try:
            nombre_validado = validar_solo_letras(nombre)
        except ValueError as e:
            dibujar(f"  ✗ {e}")
            continue

        notas = read_grades("   Ingrese las notas separadas por comas: ")
        edad = read_age("   Ingrese la edad: ")

        estudiantes.append({
            "nombre": nombre_validado,
            "notas": notas,
            "edad": edad
        })

        promedio = sum(notas) / len(notas) if notas else 0
        dibujar(
            f"   Estudiante '{nombre_validado}' agregado. Promedio: {promedio:.2f}")
        dibujar("")
        contador += 1

    if estudiantes:
        dibujar("=" * (WIDTH - 4))
        reporte = StudentReport(estudiantes)
        reporte.show_students()
        dibujar("")
        dibujar(" EXPORTANDO DATOS:")
        reporte.export_all()
    else:
        dibujar(" No se ingresaron estudiantes.")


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
