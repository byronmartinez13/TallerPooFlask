"""
Block 14 - Unpacking.
 1. Desempaqueta tupla: usuario ingresa valores separados por comas.
 2. Usa *lista para pasar argumentos a una función.
 3. Combina dos diccionarios usando ** (usuario ingresa los datos).
 4. 🎯 PRÁCTICA IA: Unpacking básico con primero, *medio, ultimo.
"""

from core.screen import dibujar, WIDTH
from utils.input_helper import read_age, read_city, read_name, read_numbers_list, read_elements_list

# ==================== EJERCICIO 1 ====================

def exercise_1():
    dibujar("=" * (WIDTH - 4))
    dibujar("UNPACKING DE TUPLA".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar(" Ingrese valores separados por comas.")
    dibujar(" El primer y último valor se asignan a variables,")
    dibujar(" los del medio a una lista.")
    dibujar(" (Ej: 100,200,300,400,500)")
    dibujar("")
    
    # Usuario ingresa los valores
    valores = read_elements_list("Ingrese los valores: ")
    
    # Convertir a tupla
    tupla_valores = tuple(valores)
    
    dibujar("")
    dibujar(f" Tupla creada: {tupla_valores}")
    dibujar("")
    
    # Unpacking: primera, *resto, ultima
    if len(tupla_valores) >= 2:
        primera, *medio, ultima = tupla_valores
        
        dibujar(" Desempaquetado (unpacking):")
        dibujar(f"  • primera = {primera}")
        dibujar(f"  • medio   = {medio}")
        dibujar(f"  • ultima  = {ultima}")
    else:
        dibujar(" Se necesitan al menos 2 elementos para el unpacking")
        if len(tupla_valores) == 1:
            primera, = tupla_valores
            dibujar(f"  • única variable = {primera}")

# ==================== EJERCICIO 2 ====================

def exercise_2():
    dibujar("=" * (WIDTH - 4))
    dibujar("USAR LISTA COMO ARGUMENTOS".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    
    def multiplicar(a, b, c):
        return a * b * c
    
    dibujar(" Función definida: multiplicar(a, b, c)")
    dibujar("   Retorna el producto de los 3 números.")
    dibujar("")
    dibujar(" Ingrese 3 números separados por comas:")
    dibujar("   (Ejemplo: 2,3,4 → resultado 24)")
    dibujar("")
    
    numeros = read_numbers_list(" Ingrese los números: ")
    
    if len(numeros) == 3:
        dibujar("")
        dibujar(f" Lista ingresada: {numeros}")
        dibujar("")
        dibujar(" Llamando a la función con *lista:")
        dibujar(f"   multiplicar(*{numeros})")
        resultado = multiplicar(*numeros)
        dibujar(f"   Resultado: {resultado}")
    else:
        dibujar("")
        dibujar(f" Se necesitan exactamente 3 números. Ingresó {len(numeros)}.")

# ==================== EJERCICIO 3 (MEJORADO) ====================

def exercise_3():
    dibujar("=" * (WIDTH - 4))
    dibujar("COMBINAR DICCIONARIOS CON **".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar("📌 Complete los datos para el primer diccionario:")
    dibujar("")
    
    # Diccionario 1 - Persona
    nombre1 = read_name("   Nombre: ")
    edad1 = read_age("   Edad: ")
    ciudad1 = read_city("   Ciudad: ")
    
    dic1 = {
        "nombre": nombre1,
        "edad": edad1,
        "ciudad": ciudad1
    }
    
    dibujar("")
    dibujar(" Complete los datos para el segundo diccionario:")
    dibujar("")
    
    # Diccionario 2 - Trabajo/Estudio
    profesion = read_name("  Profesión: ")
    pais = read_name("   País: ")
    
    dic2 = {
        "profesion": profesion,
        "pais": pais
    }
    
    dibujar("")
    dibujar("=" * 63)
    dibujar(" DICCIONARIOS ORIGINALES:")
    dibujar(f"  • Diccionario 1: {dic1}")
    dibujar(f"  • Diccionario 2: {dic2}")
    dibujar("")
    
    # Combinar usando **
    combinado = {**dic1, **dic2}
    
    dibujar(" DICCIONARIO COMBINADO :")
    dibujar(f"  {combinado}")
    dibujar("")
    


# ==================== EJERCICIO 4 - PRÁCTICA IA ====================

def exercise_4():
    dibujar("=" * (WIDTH - 4))
    dibujar("PRACTICA IA - DUNPACKING BÁSICO".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar(" Ingrese valores separados por comas.")
    dibujar("")
    
    # Usuario ingresa los valores
    valores = read_elements_list(" Ingrese los valores: ")
    
    # Convertir a tupla
    tupla_valores = tuple(valores)
    
    dibujar("")
    dibujar(f" Tupla ingresada: {tupla_valores}")
    dibujar("")
    
    if len(tupla_valores) >= 2:
        primero, *medio, ultimo = tupla_valores
        
        dibujar(" Unpacking con primero, *medio, ultimo:")
        dibujar(f"  • primero = {primero}")
        dibujar(f"  • medio   = {medio}")
        dibujar(f"  • ultimo  = {ultimo}")
    else:
        dibujar(" Se necesitan al menos 2 elementos para el unpacking")
        if len(tupla_valores) == 1:
            primero, = tupla_valores
            dibujar(f"  • único elemento = {primero}")
    


# ==================== FUNCIÓN PRINCIPAL ====================

def run_exercise(option):
    exercises = {
        "1": exercise_1,
        "2": exercise_2,
        "3": exercise_3,
        "4": exercise_4,  # 🎯 Práctica IA
    }

    selected_exercise = exercises.get(option)

    if selected_exercise:
        selected_exercise()
    else:
        dibujar("Ejercicio no válido.")
