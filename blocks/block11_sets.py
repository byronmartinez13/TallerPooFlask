"""
Block 11 - Sets.
 1. Usuario ingresa datos para conjuntos A y B. Muestra unión, intersección y diferencia.
 2. Eliminar duplicados de una lista predefinida usando set.
 3. Calcular (A|B) - (A&B) con los conjuntos del ejercicio 1 y explicar el resultado.
 4. PRÁCTICA IA: Usuario ingresa datos para conjuntos C y D (similar al ejercicio 1).
"""

from core.screen import dibujar, WIDTH
from utils.input_helper import  read_set_elements, convertir_a_conjunto

# ==================== VARIABLES GLOBALES ====================
_conjunto_a = None
_conjunto_b = None


def guardar_conjuntos(a, b):
    """Guarda los conjuntos para usar en el ejercicio 3."""
    global _conjunto_a, _conjunto_b
    _conjunto_a = a
    _conjunto_b = b


def obtener_conjuntos():
    """Obtiene los conjuntos guardados."""
    global _conjunto_a, _conjunto_b
    return _conjunto_a, _conjunto_b


# ==================== EJERCICIO 1 ====================

def exercise_1():
    global _conjunto_a, _conjunto_b

    dibujar("=" * (WIDTH - 4))
    dibujar("POPERACIONES CON CONJUNTOS".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar(" Ingrese elementos separados por comas.")
    dibujar("   Puede ingresar números o palabras.")
    dibujar("   (Ejemplo: 1,2,3,4 o rojo,azul,verde)")
    dibujar("")

    # Ingreso del conjunto A
    dibujar(" CONJUNTO A:")
    elementos_a = read_set_elements("   Ingrese los elementos: ")
    conjunto_a = convertir_a_conjunto(elementos_a)

    dibujar("")

    # Ingreso del conjunto B
    dibujar(" CONJUNTO B:")
    elementos_b = read_set_elements("   Ingrese los elementos: ")
    conjunto_b = convertir_a_conjunto(elementos_b)

    # Guardar para el ejercicio 3
    guardar_conjuntos(conjunto_a, conjunto_b)

    dibujar("")
    dibujar("=" * 40)
    dibujar("CONJUNTOS INGRESADOS:")
    dibujar(f"  • A = {conjunto_a}")
    dibujar(f"  • B = {conjunto_b}")
    dibujar("")

    # Operaciones
    union = conjunto_a | conjunto_b
    interseccion = conjunto_a & conjunto_b
    diferencia_a_b = conjunto_a - conjunto_b
    diferencia_b_a = conjunto_b - conjunto_a

    dibujar(" RESULTADOS:")
    dibujar(f"  • Unión (A | B): {union}")
    dibujar(f"  • Intersección (A & B):    {interseccion}")
    dibujar(f"  • Diferencia (A - B):      {diferencia_a_b}")
    dibujar(f"  • Diferencia (B - A):      {diferencia_b_a}")


# ==================== EJERCICIO 2 ====================

def exercise_2():

    dibujar("=" * (WIDTH - 4))
    dibujar("ELIMINAR DUPLICADOS CON SET".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    # Lista predefinida con duplicados
    lista_con_duplicados = [1, 2, 2, 3, 3, 3, 4, 5, 5, 5, 5]

    dibujar(" Lista original:")
    dibujar(f"  {lista_con_duplicados}")
    dibujar("")

    # Eliminar duplicados usando set
    conjunto_sin_duplicados = set(lista_con_duplicados)

    dibujar(" Después de convertir a set (elimina duplicados):")
    dibujar(f"  {conjunto_sin_duplicados}")
    dibujar("")

    # Convertir de vuelta a lista si se necesita
    lista_sin_duplicados = list(conjunto_sin_duplicados)
    lista_sin_duplicados.sort()

    dibujar(" Convertido de vuelta a lista y ordenado:")
    dibujar(f"  {lista_sin_duplicados}")


# ==================== EJERCICIO 3 ====================

def exercise_3():
    dibujar("=" * (WIDTH - 4))
    dibujar("PDIFERENCIA SIMETRICA (A|B) - (A&B)".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")

    conjunto_a, conjunto_b = obtener_conjuntos()

    if conjunto_a is None or conjunto_b is None:
        dibujar(" No hay conjuntos guardados.")
        dibujar("   Por favor, ejecute primero el Ejercicio 1 para")
        dibujar("   crear los conjuntos A y B.")
        return

    dibujar(" CONJUNTOS DEL EJERCICIO 1:")
    dibujar(f"  • A = {conjunto_a}")
    dibujar(f"  • B = {conjunto_b}")
    dibujar("")

    # Calcular (A|B) - (A&B) - Diferencia simétrica
    union = conjunto_a | conjunto_b
    interseccion = conjunto_a & conjunto_b
    diferencia_simetrica = union - interseccion

    # También se puede calcular con ^ (operador XOR)
    diferencia_simetrica_xor = conjunto_a ^ conjunto_b

    dibujar(" CÁLCULO PASO A PASO:")
    dibujar(f"  • Unión (A | B):              {union}")
    dibujar(f"  • Intersección (A & B):       {interseccion}")
    dibujar(f"  • (A|B) - (A&B):              {diferencia_simetrica}")
    dibujar("")

    dibujar(" EXPLICACIÓN DEL RESULTADO:")
    dibujar("  • (A|B) - (A&B) se llama DIFERENCIA SIMÉTRICA")
    dibujar("  • Son los elementos que están en A o en B,")
    dibujar("    pero NO en ambos conjuntos")
    dibujar("  • Es decir, elementos que NO son compartidos")
    dibujar("")

    # Mostrar elementos específicos
    if diferencia_simetrica:
        dibujar(" Elementos en la diferencia simétrica:")
        for elem in diferencia_simetrica:
            if elem in conjunto_a and elem not in conjunto_b:
                dibujar(f"  • {elem} → está en A pero NO en B")
            elif elem in conjunto_b and elem not in conjunto_a:
                dibujar(f"  • {elem} → está en B pero NO en A")
    else:
        dibujar(" No hay elementos en la diferencia simétrica.")
        dibujar("   Esto significa que A y B son iguales.")


# ==================== EJERCICIO 4 - PRÁCTICA IA ====================

def exercise_4():
    dibujar("=" * (WIDTH - 4))
    dibujar("PRACTICA IA - OPERACIONES CON CONJUNTOS".center(WIDTH - 2))
    dibujar("=" * (WIDTH - 4))
    dibujar("")
    dibujar(" Ingrese elementos separados por comas.")
    dibujar("   Puede ingresar números o palabras.")
    dibujar("   (Ejemplo: 1,2,3,4 o perro,gato,pez)")
    dibujar("")

    # Ingreso del conjunto C
    dibujar(" CONJUNTO C:")
    elementos_c = read_set_elements("   Ingrese los elementos: ")
    conjunto_c = convertir_a_conjunto(elementos_c)

    dibujar("")

    # Ingreso del conjunto D
    dibujar(" CONJUNTO D:")
    elementos_d = read_set_elements("   Ingrese los elementos: ")
    conjunto_d = convertir_a_conjunto(elementos_d)

    dibujar("")
    dibujar("=" * 40)
    dibujar(" CONJUNTOS INGRESADOS:")
    dibujar(f"  • C = {conjunto_c}")
    dibujar(f"  • D = {conjunto_d}")
    dibujar("")

    # Operaciones
    union = conjunto_c | conjunto_d
    interseccion = conjunto_c & conjunto_d
    diferencia_c_d = conjunto_c - conjunto_d
    diferencia_d_c = conjunto_d - conjunto_c
    diferencia_simetrica = conjunto_c ^ conjunto_d

    dibujar(" RESULTADOS:")
    dibujar(f"  • Unión (C | D):                    {union}")
    dibujar(f"  • Intersección (C & D):             {interseccion}")
    dibujar(f"  • Diferencia (C - D):               {diferencia_c_d}")
    dibujar(f"  • Diferencia (D - C):               {diferencia_d_c}")
    dibujar(f"  • Diferencia simétrica (C ^ D):     {diferencia_simetrica}")
    dibujar("")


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
