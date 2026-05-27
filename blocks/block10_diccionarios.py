"""
Block 10 - Dictionaries.
 1. Usuario ingresa nombre, edad y ciudad con validaciones.
 2. Mostrar el diccionario creado en el ejercicio 1.
 3. Demostrar referencia vs copia en diccionarios.
 4.  PRÁCTICA IA: Usuario ingresa profesión, salario y país.
"""

from core.screen import dibujar, WIDTH
from utils.input_helper import read_name, read_salary, read_age, read_city, read_country, read_profession


# ==================== VARIABLE GLOBAL PARA COMPARTIR DATOS ====================
_diccionario_persona = None
_diccionario_trabajo = None  # Para práctica IA


def guardar_diccionario_persona(diccionario):
    global _diccionario_persona
    _diccionario_persona = diccionario


def obtener_diccionario_persona():
    global _diccionario_persona
    return _diccionario_persona


def guardar_diccionario_trabajo(diccionario):
    global _diccionario_trabajo
    _diccionario_trabajo = diccionario


def obtener_diccionario_trabajo():
    global _diccionario_trabajo
    return _diccionario_trabajo


# ==================== EJERCICIO 1 ====================

def exercise_1():

    global _diccionario_persona

    dibujar("=" * (WIDTH - 4))
    dibujar("CREACION DE DICCIONARIOS".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar(" Complete los siguientes datos para crear")
    dibujar("   un diccionario de persona:")
    dibujar("")

    # Ingreso de datos con validación
    nombre = read_name(" Ingrese el nombre: ")
    edad = read_age(" Ingrese la edad: ")
    ciudad = read_city(" Ingrese la ciudad: ")

    # Crear diccionario
    persona = {
        "nombre": nombre,
        "edad": edad,
        "ciudad": ciudad
    }

    # Guardar para el ejercicio 2
    guardar_diccionario_persona(persona)

    dibujar("")
    dibujar("=" * 40)
    dibujar(" DICCIONARIO CREADO:")
    dibujar("")
    dibujar(f"  {persona}")
    dibujar("")
    dibujar(" Acceso a elementos:")
    dibujar(f"  • persona['nombre'] = {persona['nombre']}")
    dibujar(f"  • persona['edad']   = {persona['edad']}")
    dibujar(f"  • persona['ciudad'] = {persona['ciudad']}")
    dibujar("")
    dibujar(" Usando get():")
    dibujar(f"  • persona.get('nombre') = {persona.get('nombre')}")
    dibujar(
        f"  • persona.get('pais', 'No existe') = {persona.get('pais', 'No existe')}")


# ==================== EJERCICIO 2 ====================

def exercise_2():

    dibujar("=" * (WIDTH - 4))
    dibujar("MOSTRAR DICCIONARIO".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    persona = obtener_diccionario_persona()

    if persona is None:
        dibujar("⚠️ No hay ningún diccionario guardado.")
        dibujar("   Por favor, ejecute primero el Ejercicio 1 para")
        dibujar("   crear un diccionario de persona.")
        dibujar("")
    else:
        dibujar(" Diccionario guardado del Ejercicio 1:")
        dibujar("")
        dibujar(f"  {persona}")
        dibujar("")
        dibujar("📌 Iterando sobre el diccionario con items():")
        dibujar("")
        for clave, valor in persona.items():
            dibujar(f"  • {clave}: {valor}")


# ==================== EJERCICIO 3 ====================

def exercise_3():
    dibujar("=" * (WIDTH - 4))
    dibujar("REFERENCIA vs COPIA EN DICCIONARIOS".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    # Diccionario original
    datos = {"a": 1, "b": 4}

    # Crear copia por referencia (apunta al mismo objeto)
    copia = datos

    dibujar(" Diccionarios:")
    dibujar(f"  • datos = {datos}")
    dibujar(f"  • copia = datos (misma referencia)")
    dibujar("")

    # Modificar la copia
    dibujar(" Ejecutando: copia['b'] = 2")
    copia["b"] = 2
    dibujar("")

    dibujar(" Resultado después de modificar la copia:")
    dibujar(f"  • datos = {datos}")
    dibujar(f"  • copia = {copia}")
    dibujar("")


# ==================== EJERCICIO 4 - PRÁCTICA IA ====================

def exercise_4():
    # PRÁCTICA IA: Usuario ingresa profesión, salario y país.

    dibujar("=" * (WIDTH - 4))
    dibujar("PRACTICA IA - DICCIONARIO DE TRABAJO".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar(" Complete los siguientes datos para crear")
    dibujar("   un diccionario de información laboral:")
    dibujar("")

    # Ingreso de datos con validación
    profesion = read_profession(" Ingrese la profesión: ")
    salario = read_salary(" Ingrese el salario: ")
    pais = read_country(" Ingrese el país: ")

    # Crear diccionario
    trabajo = {
        "profesion": profesion,
        "salario": salario,
        "pais": pais
    }

    # Guardar para posible uso posterior
    guardar_diccionario_trabajo(trabajo)

    dibujar("")
    dibujar("=" * 40)
    dibujar("DICCIONARIO DE TRABAJO CREADO:")
    dibujar("")
    dibujar(f"  {trabajo}")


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
