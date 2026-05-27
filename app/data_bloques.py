"""
data_bloques.py
---------------
Conecta los archivos blocks/block*.py con la web.

Cómo funciona:
  - Para cada ejercicio, get_codigo(modulo, "exercise_N") extrae el código
    fuente de esa función usando inspect.getsource().
  - Cuando actualizas un ejercicio en blocks/, la web lo refleja automáticamente.

Cómo agregar un nuevo bloque:
  1. Crea blocks/block18_mibloque.py con tus funciones exercise_1(), exercise_2()...
  2. Agrega la entrada al final de la lista `bloques` siguiendo la misma estructura.
  3. Listo — aparece en la web sin tocar nada más.
"""

import inspect
import importlib
import sys
import os

# Aseguramos que la raíz del proyecto esté en el path
# para poder importar blocks/, models/, etc.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def get_codigo(nombre_modulo: str, nombre_funcion: str) -> str:
    """
    Devuelve el código fuente de una función de un módulo blocks/,
    adaptado para ejecutarse en el navegador con Pyodide.

    Transformaciones automáticas:
      - dibujar(x)  ->  print(x)
      - cinput(x)   ->  input(x)
      - Elimina imports de módulos locales
      - Inyecta definiciones de clases/funciones del proyecto cuando las detecta
      - Reemplaza llamadas a input() interactivo con valores predefinidos
    """
    # Módulos locales que no existen en Pyodide
    IMPORTS_LOCALES = (
        "from core", "from models", "from utils",
        "from mixins", "from menus",
        "import core", "import models", "import utils", "import mixins",
    )

    # Definiciones inline que se inyectan cuando el código las necesita
    INYECCIONES = {
        "Person": (
            "class Person:\n"
            "    def __init__(self, name, age):\n"
            "        self.name = name\n"
            "        self.age = age\n"
            "    def show_information(self):\n"
            "        print(f\"  Nombre: {self.name}\")\n"
            "        print(f\"  Edad: {self.age}\")\n"
        ),
        "Product": (
            "class Product:\n"
            "    def __init__(self, code, name, price):\n"
            "        if price < 0:\n"
            "            raise ValueError(\"El precio no puede ser negativo.\")\n"
            "        self.code = code\n"
            "        self.name = name\n"
            "        self.price = price\n"
            "    def show_information(self):\n"
            "        print(f\"  Código: {self.code}\")\n"
            "        print(f\"  Nombre: {self.name}\")\n"
            "        print(f\"  Precio: ${self.price}\")\n"
        ),
        "Student": (
            "class Student:\n"
            "    def __init__(self, name, grades=None):\n"
            "        self.name = name\n"
            "        self.grades = grades if grades is not None else []\n"
            "    @classmethod\n"
            "    def from_dictionary(cls, data):\n"
            "        return cls(data[\"name\"], data.get(\"grades\", []))\n"
            "    def show_information(self):\n"
            "        print(f\"  Nombre: {self.name}\")\n"
            "        print(f\"  Notas: {self.grades}\")\n"
            "    def show_average(self):\n"
            "        avg = sum(self.grades)/len(self.grades) if self.grades else 0\n"
            "        print(f\"  Estudiante: {self.name}\")\n"
            "        print(f\"  Notas: {self.grades}\")\n"
            "        print(f\"  Promedio: {avg:.2f}\")\n"
            "        return avg\n"
        ),
        "User": (
            "class User:\n"
            "    def __init__(self, email, age):\n"
            "        self.email = email\n"
            "        self.age = age\n"
            "    def validate_email(self, email):\n"
            "        return \"@\" in email and \".com\" in email\n"
            "    def validate_age(self, age):\n"
            "        return age >= 18\n"
            "    def register(self):\n"
            "        if self.validate_email(self.email) and self.validate_age(self.age):\n"
            "            print(\"  USUARIO VÁLIDO\")\n"
            "            print(f\"    Email: {self.email}\")\n"
            "            print(f\"    Edad: {self.age}\")\n"
            "            return True\n"
            "        print(\"  USUARIO INVÁLIDO\")\n"
            "        return False\n"
        ),
        "AverageMixin": (
            "class AverageMixin:\n"
            "    def calculate_average(self, grades):\n"
            "        if not grades: return 0\n"
            "        return sum(grades) / len(grades)\n"
        ),
        "ValidationMixin": (
            "class ValidationMixin:\n"
            "    def validate_email(self, email):\n"
            "        return \"@\" in email and \".com\" in email\n"
            "    def validate_age(self, age):\n"
            "        return age >= 18\n"
        ),
        "ExportMixin": (
            "import json as _json\n"
            "class ExportMixin:\n"
            "    def export_json(self, data, filename=\"export.json\"):\n"
            "        return _json.dumps(data, indent=4, ensure_ascii=False)\n"
            "    def export_csv(self, data, filename=\"export.csv\"):\n"
            "        if not data: return \"No hay datos\"\n"
            "        headers = list(data[0].keys())\n"
            "        rows = [\",\".join(headers)]\n"
            "        for item in data:\n"
            "            rows.append(\",\".join(str(item.get(h,\"\")) for h in headers))\n"
            "        return \"\\n\".join(rows)\n"
        ),
        "read_integer":       "def read_integer(msg): return int(input(msg))\n",
        "read_float":         "def read_float(msg): return float(input(msg))\n",
        "read_positive_int":  "def read_positive_int(msg): return abs(int(input(msg)))\n",
        "read_name":          "def read_name(msg): return input(msg)\n",
        "read_age":           "def read_age(msg): return int(input(msg))\n",
        "read_city":          "def read_city(msg): return input(msg)\n",
        "read_email":         "def read_email(msg): return input(msg)\n",
        "read_price":         "def read_price(msg): return float(input(msg))\n",
        "read_grades":        "def read_grades(msg): return [float(x) for x in input(msg).split(',')]\n",
        "read_code":          "def read_code(msg): return input(msg)\n",
        "read_resp":          "def read_resp(msg): return input(msg)\n",
        "read_coordinate":    "def read_coordinate(msg): return input(msg)\n",
        "read_numbers_list":  "def read_numbers_list(msg): return [float(x) for x in input(msg).split(',')]\n",
        "read_elements_list": "def read_elements_list(msg): return [x.strip() for x in input(msg).split(',')]\n",
        "read_set_elements":  "def read_set_elements(msg): return [x.strip() for x in input(msg).split(',')]\n",
        "read_any_number":    "def read_any_number(msg): return float(input(msg))\n",
        "read_positive_number": "def read_positive_number(msg): return abs(float(input(msg)))\n",
        "read_nota":          "def read_nota(msg): return float(input(msg))\n",
    }
    try:
        mod = importlib.import_module(nombre_modulo)
        fn = getattr(mod, nombre_funcion, None)
        if fn is None:
            return f"# {nombre_funcion} no encontrado en {nombre_modulo}"

        lineas = inspect.getsource(fn).splitlines()

        # Quitar la línea def exercise_N(): y normalizar indentado
        cuerpo = lineas[1:]
        indent = 0
        for l in cuerpo:
            if l.strip():
                indent = len(l) - len(l.lstrip())
                break
        if indent:
            cuerpo = [l[indent:] if l.startswith(" " * indent) else l for l in cuerpo]

        resultado = []
        for linea in cuerpo:
            stripped = linea.lstrip()

            # Saltar imports locales
            if stripped.startswith(IMPORTS_LOCALES):
                continue

            linea = linea.replace("dibujar(", "print(")
            linea = linea.replace("cinput(", "input(")

            resultado.append(linea)

        codigo = "\n".join(resultado).strip()

        # Inyectar WIDTH si se usa
        if "WIDTH" in codigo:
            codigo = "WIDTH = 65\n" + codigo

        # Inyectar definiciones de clases/funciones que se usan
        inyecciones_necesarias = []
        for nombre, definicion in INYECCIONES.items():
            if nombre in codigo:
                inyecciones_necesarias.append(definicion)

        if inyecciones_necesarias:
            codigo = "\n".join(inyecciones_necesarias) + "\n" + codigo

        return codigo

    except Exception as e:
        return f"# No se pudo leer el código: {e}"



# ---------------------------------------------------------------------------
# CÓDIGO WEB — versiones autoejecutables de ejercicios que usan input()
# Cada entrada es (bloque_id, ejercicio_num): "codigo python listo para Pyodide"
# Los valores predefinidos pueden editarse directamente en el editor del navegador.
# ---------------------------------------------------------------------------
WEB_CODE_OVERRIDES = {

# ── BLOQUE 0 ────────────────────────────────────────────────────────────────
(0, 2): """\
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def show_information(self):
        print(f"  Nombre: {self.name}")
        print(f"  Edad: {self.age}")

# Cambia los valores que quieras
person_1 = Person("Saul", 10)
person_2 = Person("Clara", 18)
person_3 = Person("Jacinto", 20)

people = [person_1, person_2, person_3]

print("Objetos creados:")
for person in people:
    person.show_information()
    print()
""",

# ── BLOQUE 1 ────────────────────────────────────────────────────────────────
(1, 1): """\
class Product:
    def __init__(self, code, name, price):
        if price < 0:
            raise ValueError("El precio no puede ser negativo.")
        self.code = code
        self.name = name
        self.price = price
    def show_information(self):
        print(f"  Código: {self.code}")
        print(f"  Nombre: {self.name}")
        print(f"  Precio: ${self.price}")

WIDTH = 65
print("=" * 63)
print("PRODUCTOS CON VALIDACIÓN DE PRECIO".center(WIDTH - 2))
print("=" * 63)
print()
print("Productos predefinidos:")
print()

try:
    producto1 = Product("P001", "Laptop", 900)
    print("  Producto 1 creado:")
    producto1.show_information()
except ValueError as e:
    print(f"  Error: {e}")

print()

try:
    producto2 = Product("P002", "Mouse", 25)
    print("  Producto 2 creado:")
    producto2.show_information()
except ValueError as e:
    print(f"  Error: {e}")

print()
print("-" * 63)
print()

# Cambia estos valores para crear tu propio producto
codigo = "P003"
nombre = "Teclado"
precio = 45.0

print(" Crear un producto nuevo:")
print()

try:
    producto3 = Product(codigo, nombre, precio)
    print("   Producto creado exitosamente:")
    producto3.show_information()
except ValueError as e:
    print(f"  Error: {e}")
""",

(1, 2): """\
class Student:
    def __init__(self, name, grades=None):
        self.name = name
        self.grades = grades if grades is not None else []
    @classmethod
    def from_dictionary(cls, data):
        return cls(data["name"], data.get("grades", []))
    def show_information(self):
        print(f"  Nombre: {self.name}")
        print(f"  Notas: {self.grades}")

WIDTH = 65
print("=" * 63)
print("ESTUDIANTES Y LISTA DE NOTAS".center(WIDTH - 2))
print("=" * 63)
print()

print(" Estudiante 1 (con notas predefinidas):")
estudiante2 = Student("Clara", [8, 9, 10])
estudiante2.show_information()

print()
print("-" * 63)
print()

print(" Estudiante 2 (creado desde diccionario):")
datos = {"name": "Stephen", "grades": [10, 10, 9, 10]}
estudiante3 = Student.from_dictionary(datos)
estudiante3.show_information()

print()
print("-" * 63)
print()

# Cambia estos valores para crear tu propio estudiante
nombre    = "María"
respuesta = "s"             # "s" para ingresar notas, "n" para omitirlas
notas_str = "7, 8, 9"      # notas separadas por coma

print(" Crear un estudiante nuevo:")
print()

if respuesta.lower() == "s":
    try:
        notas = [float(x.strip()) for x in notas_str.split(",")]
        estudiante4 = Student(nombre, notas)
    except ValueError:
        print("   Error: notas inválidas. Se creará sin notas.")
        estudiante4 = Student(nombre)
else:
    estudiante4 = Student(nombre)

print()
print("   Estudiante creado:")
estudiante4.show_information()
""",

# ── BLOQUE 4 ────────────────────────────────────────────────────────────────
(4, 1): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("SALUDO PERSONALIZADO".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()

# Cambia estos valores
name = "Ana"
age  = 22

print(f"Hola {name}, tienes {age} años.")
""",

(4, 2): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("SUMA Y PROMEDIO DE DOS NUMEROS".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()

# Cambia estos valores
number_1 = 10.0
number_2 = 5.0

total   = number_1 + number_2
average = total / 2

print()
print(f"Suma: {total}")
print(f"Promedio: {average}")
""",

(4, 3): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("CONCATENACIÓN".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()
print("Concatenar el número ingresado + 5")
print()

# Cambia este valor (debe ser un string, no un número)
number = "3"

result = number + "5"
print()
print(f"Resultado: {result}")
""",

# ── BLOQUE 5 ────────────────────────────────────────────────────────────────
(5, 1): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("PAR O IMPAR".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()

# Cambia este valor
number = 7

print()
if number % 2 == 0:
    print(f"El número {number} es PAR.")
else:
    print(f"El número {number} es IMPAR.")
""",

(5, 2): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("SISTEMA DE CALIFICACIONES".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()
print(" Rango de calificaciones:")
print("  A: 90 - 100")
print("  B: 80 - 89")
print("  C: 70 - 79")
print("  D: 0  - 69")
print()

# Cambia este valor (0-100)
grade = 85.0

print()
if grade >= 90:
    letter = "A"
elif grade >= 80:
    letter = "B"
elif grade >= 70:
    letter = "C"
else:
    letter = "D"

print(f" Calificación: {letter}")
""",

(5, 3): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("SISTEMA DE LOGIN".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()
print(" Credenciales válidas:")
print("  Usuario: admin")
print("  Contraseña: 123")
print()

# Cambia estos valores
username = "admin"
password = "123"

print()
if username == "admin" and password == "123":
    print("BIENVENIDO al sistema.")
else:
    print("ACCESO DENEGADO.")
    print("  Usuario o contraseña incorrectos.")
""",

# ── BLOQUE 7 ────────────────────────────────────────────────────────────────
(7, 1): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("DOBLE DE UN NUMERO".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()

def double_number(number):
    return number * 2

# Cambia este valor
numero = 5.0

resultado = double_number(numero)
print()
print(f" El doble de {numero} es {resultado}")
""",

(7, 2): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("SUMA DE MULTIPLES NUMEROS (*ARGS)".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()

def sum_numbers(*numbers):
    return sum(numbers)

# Cambia estos valores (lista de números)
numeros = [10, 20, 30]

resultado = sum_numbers(*numeros)
print()
print(f" Números ingresados: {numeros}")
print(f" La suma es: {resultado}")
""",

(7, 3): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("CALCULAR FACTORIAL".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()

def calculate_factorial(number):
    if number == 0:
        return 1
    return number * calculate_factorial(number - 1)

# Cambia este valor
numero = 5

resultado = calculate_factorial(numero)
print()
print(f" El factorial de {numero} es: {resultado}")

if numero <= 10:
    calculo = " × ".join(str(i) for i in range(numero, 0, -1))
    print(f"  ({calculo} = {resultado})")
""",

# ── BLOQUE 8 ────────────────────────────────────────────────────────────────
(8, 1): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("LISTA PREDEFINIDA + AGREGAR ELEMENTOS".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()

elements = ["Manzana", "Pera", "Uva", "Sandía"]
print(" Lista predefinida:")
print(f"  {elements}")
print()

# Cambia estos elementos a agregar
nuevos_elementos = ["Fresa", "Mango", "Limón"]

elements.extend(nuevos_elementos)
print(" Lista actualizada:")
print(f"  {elements}")
print()

elements.sort()
print(" Lista ordenada alfabéticamente:")
print(f"  {elements}")
""",

(8, 2): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("ANALISIS DE LISTA DE NUMEROS".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()

# Cambia estos números
numeros = [5, 8, 2, 10, 3]

suma    = sum(numeros)
minimo  = min(numeros)
maximo  = max(numeros)

print()
print(" Lista ingresada:")
print(f"  {numeros}")
print()
print(" Resultados:")
print(f"  • Suma:     {suma}")
print(f"  • Mínimo:   {minimo}")
print(f"  • Máximo:   {maximo}")

numeros_ordenados = sorted(numeros)
print(" Números ordenados (menor a mayor):")
print(f"  {numeros_ordenados}")
""",

# ── BLOQUE 9 ────────────────────────────────────────────────────────────────
(9, 1): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("INMUTABILIDAD EN TUPLAS".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()

tupla_original = (10, 20, 30, 40)

print(" Tupla original:")
print(f"  {tupla_original}")
print()

# Cambia este valor (intento de modificación)
nuevo_valor = "99"

print()
print(" Intentando modificar la tupla...")
print()

try:
    tupla_original[0] = nuevo_valor
except TypeError as error:
    print(f" ERROR: {error}")
    print()
    print("  • Las tuplas son estructuras INMUTABLES")
    print("  • Una vez creadas, no se pueden modificar")
""",

(9, 2): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("UNPACKING".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()

# Cambia estos valores
lista_valores = ["100", "200", "300", "400", "500"]

print()
print(f"Lista creada: {lista_valores}")
print()

if len(lista_valores) >= 2:
    a, b, *resto = lista_valores
    print(" Desempaquetado (unpacking):")
    print(f"  • primera = {a}")
    print(f"  • medio   = {b}")
    print(f"  • ultima  = {resto}")
else:
    print(" Se necesitan al menos 2 elementos para el unpacking")
""",

(9, 3): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("SISTEMA DE COORDENADAS".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()

# Cambia estas coordenadas (lista de tuplas x, y)
coordenadas = [(3, 4), (0, 0), (1, 5), (6, 8)]

print(" COORDENADAS:")
print()
for i, (x, y) in enumerate(coordenadas, 1):
    print(f"  Coordenada {i}: x = {x}, y = {y}")

print()
for x, y in coordenadas:
    print(f"  • x = {x:>8} | y = {y:>8}")
""",

# ── BLOQUE 10 ───────────────────────────────────────────────────────────────
(10, 1): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("CREACION DE DICCIONARIOS".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()

# Cambia estos valores
nombre = "Carlos"
edad   = 28
ciudad = "Guayaquil"

persona = {
    "nombre": nombre,
    "edad":   edad,
    "ciudad": ciudad
}

print()
print("=" * 40)
print(" DICCIONARIO CREADO:")
print()
print(f"  {persona}")
print()
print(" Acceso a elementos:")
print(f"  • persona['nombre'] = {persona['nombre']}")
print(f"  • persona['edad']   = {persona['edad']}")
print(f"  • persona['ciudad'] = {persona['ciudad']}")
print()
print(" Usando get():")
print(f"  • persona.get('nombre') = {persona.get('nombre')}")
print(f"  • persona.get('pais', 'No existe') = {persona.get('pais', 'No existe')}")
""",

# ── BLOQUE 11 ───────────────────────────────────────────────────────────────
(11, 1): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("OPERACIONES CON CONJUNTOS".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()

# Cambia estos elementos
elementos_a = [1, 2, 3, 4]
elementos_b = [3, 4, 5, 6]

conjunto_a = set(elementos_a)
conjunto_b = set(elementos_b)

print()
print("=" * 40)
print("CONJUNTOS:")
print(f"  • A = {conjunto_a}")
print(f"  • B = {conjunto_b}")
print()

union          = conjunto_a | conjunto_b
interseccion   = conjunto_a & conjunto_b
diferencia_a_b = conjunto_a - conjunto_b
diferencia_b_a = conjunto_b - conjunto_a

print(" RESULTADOS:")
print(f"  • Unión (A | B):          {union}")
print(f"  • Intersección (A & B):   {interseccion}")
print(f"  • Diferencia (A - B):     {diferencia_a_b}")
print(f"  • Diferencia (B - A):     {diferencia_b_a}")
""",

# ── BLOQUE 12 ───────────────────────────────────────────────────────────────
(12, 1): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("CAPTURAR VALUE ERROR".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()
print("Intente ingresar un número entero.")
print("   Si ingresa letras, se capturará el error.")
print()

# Cambia este valor — prueba con "abc" para ver el ValueError
entrada = "42"

try:
    valor = int(entrada)
    print()
    print(f" Número ingresado: {valor}")
except ValueError:
    print()
    print("Error: debe ingresar un número entero.")
    print("   (Se capturó ValueError)")
""",

(12, 2): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("CAPTURAR INDEX ERROR".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()

lista = [10, 20, 30, 40, 50]

print(" Lista predefinida:")
print(f"  {lista}")
print()
print(f"  • La lista tiene {len(lista)} elementos (índices 0 al {len(lista)-1})")
print()

# Cambia este valor — prueba con 10 para ver el IndexError
indice = 2

try:
    elemento = lista[indice]
    print()
    print(f" Elemento en el índice {indice}: {elemento}")
except IndexError:
    print()
    print(" Error: el índice está fuera del rango de la lista.")
    print(f"   La lista tiene índices del 0 al {len(lista)-1}")
    print("   (Se capturó IndexError)")
""",

(12, 3): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("CAPTURAR ValueError Y ZeroDivisionError".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()

# Cambia estos valores — prueba numero2 = 0 para ver ZeroDivisionError
numero1 = 10
numero2 = 2

try:
    resultado = numero1 / numero2
    print()
    print(f" Resultado de {numero1} ÷ {numero2} = {resultado}")
except ZeroDivisionError:
    print()
    print(" Error: no se puede dividir entre cero.")
    print("   (Se capturó ZeroDivisionError)")
except ValueError:
    print()
    print(" Error: valores inválidos.")
    print("   (Se capturó ValueError)")
""",

# ── BLOQUE 13 ───────────────────────────────────────────────────────────────
(13, 2): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("DECORADOR CON VALIDACIÓN POSITIVA".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()

def validate_positive(function):
    def wrapper(number):
        if number <= 0:
            print("Error: El número debe ser positivo.")
            return None
        return function(number)
    return wrapper

@validate_positive
def calculate_square(number):
    print(f"El cuadrado de {number} es: {number ** 2}")
    return number ** 2

# Cambia este valor — prueba con -3 para ver la validación
numero = 4.0

print()
resultado = calculate_square(numero)
""",

# ── BLOQUE 14 ───────────────────────────────────────────────────────────────
(14, 1): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("UNPACKING DE TUPLA".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()

# Cambia estos valores
valores = ["100", "200", "300", "400", "500"]

tupla_valores = tuple(valores)

print()
print(f" Tupla creada: {tupla_valores}")
print()

if len(tupla_valores) >= 2:
    primera, *medio, ultima = tupla_valores
    print(" Desempaquetado (unpacking):")
    print(f"  • primera = {primera}")
    print(f"  • medio   = {medio}")
    print(f"  • ultima  = {ultima}")
else:
    print(" Se necesitan al menos 2 elementos para el unpacking")
""",

(14, 2): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("USAR LISTA COMO ARGUMENTOS".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()

def multiplicar(a, b, c):
    return a * b * c

print(" Función definida: multiplicar(a, b, c)")
print("   Retorna el producto de los 3 números.")
print()

# Cambia estos 3 números
numeros = [2, 3, 4]

if len(numeros) == 3:
    print()
    print(f" Lista ingresada: {numeros}")
    print()
    print(" Llamando a la función con *lista:")
    print(f"   multiplicar(*{numeros})")
    resultado = multiplicar(*numeros)
    print(f"   Resultado: {resultado}")
else:
    print(f" Se necesitan exactamente 3 números.")
""",

(14, 3): """\
WIDTH = 65
print("=" * (WIDTH - 4))
print("COMBINAR DICCIONARIOS CON **".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()

# Cambia estos valores
nombre1   = "Ana"
edad1     = 25
ciudad1   = "Quito"
profesion = "Ingeniera"
pais      = "Ecuador"

dic1 = {"nombre": nombre1, "edad": edad1, "ciudad": ciudad1}
dic2 = {"profesion": profesion, "pais": pais}

print(" DICCIONARIOS ORIGINALES:")
print(f"  • Diccionario 1: {dic1}")
print(f"  • Diccionario 2: {dic2}")
print()

combinado = {**dic1, **dic2}

print(" DICCIONARIO COMBINADO:")
print(f"  {combinado}")
""",

# ── BLOQUE 17 ───────────────────────────────────────────────────────────────
(17, 1): """\
class Student:
    def __init__(self, name, grades=None):
        self.name = name
        self.grades = grades if grades is not None else []
    def show_average(self):
        avg = sum(self.grades)/len(self.grades) if self.grades else 0
        print(f"  Estudiante: {self.name}")
        print(f"  Notas: {self.grades}")
        print(f"  Promedio: {avg:.2f}")
        return avg

WIDTH = 65
print("=" * (WIDTH - 4))
print("CALCULAR PROMEDIO POR MEDIO DE MIXIN".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()

# Cambia estos valores
nombre = "Mario"
notas  = [8, 9, 7, 10]

print("=" * (WIDTH - 4))
print(" RESULTADO:")
print()

estudiante = Student(nombre, notas)
estudiante.show_average()
""",

(17, 2): """\
class User:
    def __init__(self, email, age):
        self.email = email
        self.age   = age
    def validate_email(self, email):
        return "@" in email and ".com" in email
    def validate_age(self, age):
        return age >= 18
    def register(self):
        if self.validate_email(self.email) and self.validate_age(self.age):
            print("  USUARIO VÁLIDO")
            print(f"    Email: {self.email}")
            print(f"    Edad: {self.age}")
            return True
        else:
            print("  USUARIO INVÁLIDO")
            if not self.validate_email(self.email):
                print("    • Email inválido (debe tener @ y .com)")
            if not self.validate_age(self.age):
                print("    • Edad inválida (debe ser >= 18)")
            return False

WIDTH = 65
print("=" * (WIDTH - 4))
print("VALIDAR USUARIO POR MEDIO DE MIXIN".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()

# Cambia estos valores
email = "ana@mail.com"
edad  = 25

print()
print("=" * (WIDTH - 4))
print(" RESULTADO DE VALIDACIÓN:")
print()

usuario = User(email, edad)
usuario.register()
""",

(17, 3): """\
import json

class ExportMixin:
    def export_json(self, data, filename="export.json"):
        return json.dumps(data, indent=4, ensure_ascii=False)
    def export_csv(self, data, filename="export.csv"):
        if not data:
            return "No hay datos"
        headers = list(data[0].keys())
        rows = [",".join(headers)]
        for item in data:
            rows.append(",".join(str(item.get(h,"")) for h in headers))
        sep = chr(10)
        return sep.join(rows)

class Report(ExportMixin):
    def __init__(self, products):
        self.products = products
    def show_products(self):
        print(" PRODUCTOS INGRESADOS:")
        for i, p in enumerate(self.products, 1):
            print(f"  {i}. {p['nombre']} - ${p['precio']} - {p['categoria']}")
    def export_all(self):
        print(" JSON exportado:")
        print(self.export_json(self.products))
        print()
        print(" CSV exportado:")
        print(self.export_csv(self.products))

WIDTH = 65
print("=" * (WIDTH - 4))
print("EXPORTAR DATOS POR MEDIO DE MIXIN".center(WIDTH - 2))
print("=" * (WIDTH - 4))
print()

# Cambia estos productos
productos = [
    {"nombre": "Laptop",  "precio": 900.0, "categoria": "Tecnología"},
    {"nombre": "Mouse",   "precio": 25.0,  "categoria": "Accesorios"},
    {"nombre": "Teclado", "precio": 45.0,  "categoria": "Accesorios"},
]

reporte = Report(productos)
reporte.show_products()
print()
print(" EXPORTANDO DATOS:")
reporte.export_all()
""",
}


# ---------------------------------------------------------------------------
# METADATOS DE LOS BLOQUES
# El campo "codigo" se llena automáticamente desde blocks/block*.py
# ---------------------------------------------------------------------------

bloques = [
    {
        "id": 0,
        "titulo": "Introducción a la POO",
        "icono": "🧩",
        "color": "teal",
        "descripcion_corta": "¿Qué es la Programación Orientada a Objetos? Descubre los conceptos fundamentales.",
        "introduccion": (
            "La Programación Orientada a Objetos (POO) es un paradigma de programación "
            "que organiza el código en torno a objetos, que son instancias de clases. "
            "Una clase es como un molde o plantilla que define las propiedades (atributos) "
            "y comportamientos (métodos) que tendrá cada objeto creada a partir de ella. "
            "Python es un lenguaje que soporta la POO de forma natural y elegante."
        ),
        "conceptos": ["Clase", "Objeto", "Instancia", "Atributos", "Métodos"],
        "ejercicios": [
            {
                "num": 1,
                "titulo": "Clases de un sistema",
                "descripcion": "Identifica 5 clases para modelar un sistema de biblioteca.",
                "modulo": "blocks.block0_intro_Poo",
                "funcion": "exercise_1",
                "resultado": "Libro\nUsuario\nGénero\nAutor\nPréstamo",
                "nivel": "Básico",
            },
            {
                "num": 2,
                "titulo": "Clase Persona",
                "descripcion": "Crea la clase Persona con nombre y edad, luego instancia 3 objetos diferentes.",
                "modulo": "blocks.block0_intro_Poo",
                "funcion": "exercise_2",
                "resultado": "Saul tiene 10 años\nClara tiene 18 años\nJacinto tiene 20 años",
                "nivel": "Básico",
            },
            {
                "num": 3,
                "titulo": "Clase vs Objeto",
                "descripcion": "Explica con tus palabras la diferencia entre clase y objeto.",
                "modulo": "blocks.block0_intro_Poo",
                "funcion": "exercise_3",
                "resultado": "Clase: molde que define atributos y métodos.\nObjeto: instancia concreta de una clase.",
                "nivel": "Básico",
            },
        ],
    },
    {
        "id": 1,
        "titulo": "Constructor __init__",
        "icono": "🏗️",
        "color": "blue",
        "descripcion_corta": "Aprende a inicializar objetos con el constructor __init__ y validar atributos.",
        "introduccion": (
            "El método especial __init__ es el constructor de una clase en Python. "
            "Se ejecuta automáticamente cada vez que se crea una nueva instancia (objeto). "
            "Dentro de él puedes definir los atributos iniciales del objeto, validar los "
            "datos de entrada y preparar el estado interno. También aprenderás a crear "
            "métodos de clase alternativos usando @classmethod."
        ),
        "conceptos": ["__init__", "self", "@classmethod", "Validación", "Atributos de instancia"],
        "ejercicios": [
            {
                "num": 1,
                "titulo": "Clase Producto con validación",
                "descripcion": "Clase Producto con código, nombre y precio. Valida que el precio no sea negativo.",
                "modulo": "blocks.block1_constructor",
                "funcion": "exercise_1",
                "resultado": "[P001] Laptop — $900",
                "nivel": "Intermedio",
            },
            {
                "num": 2,
                "titulo": "Clase Estudiante con @classmethod",
                "descripcion": "Clase Estudiante con nombre y notas. Crea un método de clase desde_diccionario.",
                "modulo": "blocks.block1_constructor",
                "funcion": "exercise_2",
                "resultado": "María — Promedio: 8.33",
                "nivel": "Intermedio",
            },
        ],
    },
    {
        "id": 2,
        "titulo": "Tipos de Datos",
        "icono": "📦",
        "color": "purple",
        "descripcion_corta": "Explora todos los tipos de datos de Python: simples y complejos.",
        "introduccion": (
            "Python tiene una rica variedad de tipos de datos integrados. Los tipos simples "
            "incluyen int, float, str, bool y None. Los tipos complejos incluyen listas, "
            "tuplas, diccionarios y conjuntos. Conocerlos bien te permite elegir la "
            "estructura correcta para cada problema y escribir código más eficiente."
        ),
        "conceptos": ["int", "float", "str", "bool", "list", "tuple", "dict", "set"],
        "ejercicios": [
            {
                "num": 1,
                "titulo": "Variables de todos los tipos",
                "descripcion": "Declara una variable de cada tipo simple y complejo e imprímelas.",
                "modulo": "blocks.block2_tipos_de_datos",
                "funcion": "exercise_1",
                "resultado": "int:   10\nfloat: 3.14\nstr:   Hola Python\nbool:  True",
                "nivel": "Básico",
            },
            {
                "num": 2,
                "titulo": "Slicing en listas",
                "descripcion": "Crea una lista con 5 elementos. Imprime el primero, el último y lista[1:4].",
                "modulo": "blocks.block2_tipos_de_datos",
                "funcion": "exercise_2",
                "resultado": "Primero: 10\nÚltimo: 50\nPosiciones 1-3: [20, 30, 40]",
                "nivel": "Básico",
            },
            {
                "num": 3,
                "titulo": "Clase con tipos mixtos",
                "descripcion": "Crea una clase con un método que declare un str, una list y un dict.",
                "modulo": "blocks.block2_tipos_de_datos",
                "funcion": "exercise_3",
                "resultado": "Python es genial [1, 2, 3] {'clave': 'valor'}",
                "nivel": "Básico",
            },
        ],
    },
    {
        "id": 3,
        "titulo": "Operadores",
        "icono": "➕",
        "color": "orange",
        "descripcion_corta": "Domina los operadores aritméticos, de comparación e identidad.",
        "introduccion": (
            "Los operadores son símbolos especiales que realizan operaciones sobre valores. "
            "Python incluye operadores aritméticos (+, -, *, /, //, %, **), de comparación "
            "(==, !=, <, >), lógicos (and, or, not) e identidad (is, is not). "
            "También existe una diferencia crucial entre == (igualdad de valor) e is (identidad de objeto)."
        ),
        "conceptos": ["Aritméticos", "Comparación", "Lógicos", "Identidad (is)", "Precedencia"],
        "ejercicios": [
            {
                "num": 1,
                "titulo": "Operadores aritméticos",
                "descripcion": "Con a=20, b=4 imprime todos los operadores aritméticos y sus resultados.",
                "modulo": "blocks.block3_operadores",
                "funcion": "exercise_1",
                "resultado": "Suma: 24\nResta: 16\nMultiplicación: 80\nDivisión: 5.0",
                "nivel": "Básico",
            },
            {
                "num": 2,
                "titulo": "== vs is",
                "descripcion": "Crea dos listas idénticas y demuestra que == es True pero is es False.",
                "modulo": "blocks.block3_operadores",
                "funcion": "exercise_2",
                "resultado": "list_a == list_b: True\nlist_a is list_b: False\nlist_a is list_c: True",
                "nivel": "Intermedio",
            },
            {
                "num": 3,
                "titulo": "Precedencia de operadores",
                "descripcion": "Evalúa: x = 2 + 1 * 2 % 2 + (2**1)//2 y explica el orden.",
                "modulo": "blocks.block3_operadores",
                "funcion": "exercise_3",
                "resultado": "Resultado: 3",
                "nivel": "Avanzado",
            },
        ],
    },
    {
        "id": 4,
        "titulo": "Entrada y Salida",
        "icono": "⌨️",
        "color": "green",
        "descripcion_corta": "Interactúa con el usuario usando input() y muestra resultados con print().",
        "introduccion": (
            "La interacción con el usuario es fundamental en cualquier programa. "
            "Python usa input() para capturar datos del teclado (siempre devuelve str) "
            "y print() para mostrar resultados. Las f-strings son la forma moderna y "
            "legible de formatear cadenas con valores de variables."
        ),
        "conceptos": ["input()", "print()", "f-strings", "int()", "float()", "Conversión de tipos"],
        "ejercicios": [
            {
                "num": 1,
                "titulo": "Saludo personalizado",
                "descripcion": "Solicita nombre y edad; muestra un mensaje personalizado con f-string.",
                "modulo": "blocks.block4_entrada_y_salida",
                "funcion": "exercise_1",
                "resultado": "¡Hola Ana! Tienes 22 años.",
                "nivel": "Básico",
            },
            {
                "num": 2,
                "titulo": "Suma y promedio",
                "descripcion": "Lee dos números, calcula su suma y promedio, e imprímelos.",
                "modulo": "blocks.block4_entrada_y_salida",
                "funcion": "exercise_2",
                "resultado": "Suma: 15.0\nPromedio: 7.5",
                "nivel": "Básico",
            },
            {
                "num": 3,
                "titulo": "Concatenación sin conversión",
                "descripcion": "Sin convertir el input, imprime número + '5'. ¿Qué pasa?",
                "modulo": "blocks.block4_entrada_y_salida",
                "funcion": "exercise_3",
                "resultado": "35  ← concatenación de \"3\" + \"5\", no suma aritmética",
                "nivel": "Básico",
            },
        ],
    },
    {
        "id": 5,
        "titulo": "Condicionales",
        "icono": "🔀",
        "color": "red",
        "descripcion_corta": "Toma decisiones en tu código con if, elif y else.",
        "introduccion": (
            "Las estructuras condicionales permiten que el programa tome decisiones "
            "según el valor de una expresión. En Python se usan if, elif y else. "
            "La indentación es obligatoria y define los bloques de código. "
            "También puedes usar expresiones condicionales en una sola línea (ternario)."
        ),
        "conceptos": ["if", "elif", "else", "Operadores lógicos", "Ternario"],
        "ejercicios": [
            {
                "num": 1,
                "titulo": "Par o impar",
                "descripcion": "Programa que determine si un número ingresado es par o impar.",
                "modulo": "blocks.block5_condicionales",
                "funcion": "exercise_1",
                "resultado": "7 es IMPAR",
                "nivel": "Básico",
            },
            {
                "num": 2,
                "titulo": "Calificación en letras",
                "descripcion": "Asigna calificación letra (A, B, C, D) según nota numérica (0-100).",
                "modulo": "blocks.block5_condicionales",
                "funcion": "exercise_2",
                "resultado": "Tu calificación es: B",
                "nivel": "Básico",
            },
            {
                "num": 3,
                "titulo": "Sistema de login",
                "descripcion": "Login: usuario=='admin' y password=='123' → 'Bienvenido'; si no → 'Acceso denegado'.",
                "modulo": "blocks.block5_condicionales",
                "funcion": "exercise_3",
                "resultado": "✅ Bienvenido, admin!",
                "nivel": "Básico",
            },
        ],
    },
    {
        "id": 6,
        "titulo": "Bucles",
        "icono": "🔁",
        "color": "cyan",
        "descripcion_corta": "Repite tareas eficientemente con while, for y list comprehensions.",
        "introduccion": (
            "Los bucles te permiten ejecutar un bloque de código múltiples veces. "
            "while repite mientras una condición sea verdadera. "
            "for itera sobre cualquier secuencia (listas, rangos, cadenas). "
            "enumerate() agrega índices automáticamente. "
            "Las list comprehensions son una forma pythónica y concisa de crear listas."
        ),
        "conceptos": ["while", "for", "range()", "enumerate()", "List comprehension", "break/continue"],
        "ejercicios": [
            {
                "num": 1,
                "titulo": "While: 1 al 10",
                "descripcion": "Imprime los números del 1 al 10 con while.",
                "modulo": "blocks.block6_bucless",
                "funcion": "exercise_1",
                "resultado": "1\n2\n3\n4\n5\n6\n7\n8\n9\n10",
                "nivel": "Básico",
            },
            {
                "num": 2,
                "titulo": "enumerate() con frutas",
                "descripcion": "Recorre una lista de frutas con enumerate() e imprime índice y nombre.",
                "modulo": "blocks.block6_bucless",
                "funcion": "exercise_2",
                "resultado": "0: Manzana\n1: Pera\n2: Uva\n3: Sandía",
                "nivel": "Básico",
            },
            {
                "num": 3,
                "titulo": "List comprehension",
                "descripcion": "Crea lista de cuadrados de pares del 1 al 10 usando list comprehension.",
                "modulo": "blocks.block6_bucless",
                "funcion": "exercise_3",
                "resultado": "[4, 16, 36, 64, 100]",
                "nivel": "Intermedio",
            },
        ],
    },
    {
        "id": 7,
        "titulo": "Funciones",
        "icono": "⚙️",
        "color": "indigo",
        "descripcion_corta": "Organiza tu código en funciones reutilizables, incluye recursividad.",
        "introduccion": (
            "Las funciones son bloques de código reutilizables que realizan una tarea específica. "
            "Se definen con def y pueden recibir parámetros y devolver valores con return. "
            "*args permite recibir un número variable de argumentos. "
            "La recursividad es cuando una función se llama a sí misma para resolver subproblemas."
        ),
        "conceptos": ["def", "return", "*args", "**kwargs", "Recursividad", "Parámetros por defecto"],
        "ejercicios": [
            {
                "num": 1,
                "titulo": "Doble de un número",
                "descripcion": "Función que calcule el doble de un número.",
                "modulo": "blocks.block7_funciones",
                "funcion": "exercise_1",
                "resultado": "10\n7.0",
                "nivel": "Básico",
            },
            {
                "num": 2,
                "titulo": "Suma con *args",
                "descripcion": "Función que sume todos los elementos de una lista con *args.",
                "modulo": "blocks.block7_funciones",
                "funcion": "exercise_2",
                "resultado": "6\n100",
                "nivel": "Intermedio",
            },
            {
                "num": 3,
                "titulo": "Factorial recursivo",
                "descripcion": "Función recursiva para calcular el factorial de n.",
                "modulo": "blocks.block7_funciones",
                "funcion": "exercise_3",
                "resultado": "120\n1",
                "nivel": "Avanzado",
            },
        ],
    },
    {
        "id": 8,
        "titulo": "Listas",
        "icono": "📋",
        "color": "lime",
        "descripcion_corta": "Maneja colecciones ordenadas y mutables con todo el poder de las listas.",
        "introduccion": (
            "Las listas son colecciones ordenadas y mutables en Python. "
            "Permiten almacenar elementos de cualquier tipo, agregar, eliminar y modificar "
            "elementos. También es importante entender la diferencia entre copiar por "
            "referencia y por valor para evitar errores sutiles en tu código."
        ),
        "conceptos": ["append()", "extend()", "remove()", "Slicing", "Referencia vs Copia", "sort()"],
        "ejercicios": [
            {
                "num": 1,
                "titulo": "Agregar elementos",
                "descripcion": "Lista predefinida + agregar más elementos.",
                "modulo": "blocks.block8_listas",
                "funcion": "exercise_1",
                "resultado": "['manzana', 'pera', 'uva', 'melón']",
                "nivel": "Básico",
            },
            {
                "num": 2,
                "titulo": "Min, max y suma",
                "descripcion": "Ingresa números, calcula suma, mínimo y máximo.",
                "modulo": "blocks.block8_listas",
                "funcion": "exercise_2",
                "resultado": "Suma: 108\nMin:  4\nMax:  42",
                "nivel": "Básico",
            },
            {
                "num": 3,
                "titulo": "Referencia vs copia",
                "descripcion": "Demostrar diferencia entre referencia y copia en listas.",
                "modulo": "blocks.block8_listas",
                "funcion": "exercise_3",
                "resultado": "Original:    [1, 2, 3, 4]\nReferencia:  [1, 2, 3, 4]\nCopia:       [1, 2, 3]",
                "nivel": "Intermedio",
            },
        ],
    },
    {
        "id": 9,
        "titulo": "Tuplas",
        "icono": "🔒",
        "color": "pink",
        "descripcion_corta": "Colecciones inmutables perfectas para datos que no deben cambiar.",
        "introduccion": (
            "Las tuplas son como listas pero inmutables: una vez creadas, sus elementos "
            "no pueden modificarse. Son más eficientes en memoria que las listas. "
            "El unpacking de tuplas permite asignar múltiples variables en una sola línea, "
            "y son muy usadas para representar coordenadas y datos fijos."
        ),
        "conceptos": ["Inmutabilidad", "Unpacking", "Tupla de un elemento", "Coordenadas", "Namedtuple"],
        "ejercicios": [
            {
                "num": 1,
                "titulo": "Inmutabilidad",
                "descripcion": "Demostrar inmutabilidad: intenta modificar una tupla.",
                "modulo": "blocks.block9_tuplas",
                "funcion": "exercise_1",
                "resultado": "rojo\nError: 'tuple' object does not support item assignment",
                "nivel": "Básico",
            },
            {
                "num": 2,
                "titulo": "Unpacking",
                "descripcion": "Unpacking: desempaqueta los valores de una tupla.",
                "modulo": "blocks.block9_tuplas",
                "funcion": "exercise_2",
                "resultado": "x=10, y=20, z=30\n1 [2, 3, 4] 5",
                "nivel": "Intermedio",
            },
            {
                "num": 3,
                "titulo": "Coordenadas",
                "descripcion": "Usa tuplas para representar pares de coordenadas (x, y).",
                "modulo": "blocks.block9_tuplas",
                "funcion": "exercise_3",
                "resultado": "(0,0) → distancia: 0.00\n(3,4) → distancia: 5.00\n(1,1) → distancia: 1.41",
                "nivel": "Intermedio",
            },
        ],
    },
    {
        "id": 10,
        "titulo": "Diccionarios",
        "icono": "📖",
        "color": "amber",
        "descripcion_corta": "Almacena pares clave-valor para estructurar datos con significado.",
        "introduccion": (
            "Los diccionarios son colecciones de pares clave-valor. Son extremadamente "
            "útiles para representar objetos del mundo real (una persona, un producto). "
            "Cada clave debe ser única e inmutable. Los diccionarios son mutables y desde "
            "Python 3.7 mantienen el orden de inserción."
        ),
        "conceptos": ["Clave-Valor", "get()", "keys()", "values()", "items()", "Referencia vs Copia"],
        "ejercicios": [
            {
                "num": 1,
                "titulo": "Crear un diccionario persona",
                "descripcion": "Crea un diccionario con nombre, edad y ciudad con validaciones.",
                "modulo": "blocks.block10_diccionarios",
                "funcion": "exercise_1",
                "resultado": "{'nombre': 'Carlos', 'edad': 28, 'ciudad': 'Guayaquil'}",
                "nivel": "Básico",
            },
            {
                "num": 2,
                "titulo": "Recorrer con items()",
                "descripcion": "Muestra el diccionario iterando con items().",
                "modulo": "blocks.block10_diccionarios",
                "funcion": "exercise_2",
                "resultado": "nombre: Ana\nedad: 25\nciudad: Quito",
                "nivel": "Básico",
            },
            {
                "num": 3,
                "titulo": "Referencia vs copia",
                "descripcion": "Demostrar referencia vs copia en diccionarios.",
                "modulo": "blocks.block10_diccionarios",
                "funcion": "exercise_3",
                "resultado": "Original:   {'a': 1, 'b': 2}\nReferencia: {'a': 1, 'b': 2}\nCopia:      {'a': 1}",
                "nivel": "Intermedio",
            },
        ],
    },
    {
        "id": 11,
        "titulo": "Sets (Conjuntos)",
        "icono": "🔵",
        "color": "violet",
        "descripcion_corta": "Opera con conjuntos: unión, intersección, diferencia y más.",
        "introduccion": (
            "Los sets (conjuntos) son colecciones desordenadas sin elementos duplicados. "
            "Son perfectos para eliminar duplicados y realizar operaciones matemáticas "
            "de conjuntos como unión (|), intersección (&) y diferencia (-). "
            "Los elementos deben ser inmutables."
        ),
        "conceptos": ["Unicidad", "union()", "intersection()", "difference()", "Eliminar duplicados"],
        "ejercicios": [
            {
                "num": 1,
                "titulo": "Operaciones de conjuntos",
                "descripcion": "Muestra unión, intersección y diferencia de dos conjuntos.",
                "modulo": "blocks.block11_sets",
                "funcion": "exercise_1",
                "resultado": "Unión: {1, 2, 3, 4, 5, 6}\nIntersección: {3, 4}\nDiferencia: {1, 2}",
                "nivel": "Intermedio",
            },
            {
                "num": 2,
                "titulo": "Eliminar duplicados",
                "descripcion": "Eliminar duplicados de una lista predefinida usando set.",
                "modulo": "blocks.block11_sets",
                "funcion": "exercise_2",
                "resultado": "[1, 2, 3, 4]",
                "nivel": "Básico",
            },
            {
                "num": 3,
                "titulo": "Diferencia simétrica",
                "descripcion": "Calcula (A|B) - (A&B) y explica el resultado.",
                "modulo": "blocks.block11_sets",
                "funcion": "exercise_3",
                "resultado": "Diferencia simétrica: {1, 2, 5, 6}",
                "nivel": "Avanzado",
            },
        ],
    },
    {
        "id": 12,
        "titulo": "Excepciones",
        "icono": "🛡️",
        "color": "rose",
        "descripcion_corta": "Maneja errores con elegancia usando try, except y finally.",
        "introduccion": (
            "Las excepciones son errores que ocurren durante la ejecución. "
            "Python ofrece try/except para capturarlas y manejarlas sin que el programa "
            "se detenga bruscamente. Puedes capturar errores específicos (ValueError, "
            "IndexError, ZeroDivisionError) o usar finally para código que siempre ejecuta."
        ),
        "conceptos": ["try/except", "ValueError", "IndexError", "ZeroDivisionError", "finally", "raise"],
        "ejercicios": [
            {
                "num": 1,
                "titulo": "Capturar ValueError",
                "descripcion": "Captura el ValueError al convertir input del usuario a int.",
                "modulo": "blocks.block12_excepciones",
                "funcion": "exercise_1",
                "resultado": "¡Eso no es un número entero!",
                "nivel": "Básico",
            },
            {
                "num": 2,
                "titulo": "IndexError en lista",
                "descripcion": "Lista predefinida, usuario ingresa índice a acceder. Captura IndexError.",
                "modulo": "blocks.block12_excepciones",
                "funcion": "exercise_2",
                "resultado": "Índice fuera de rango (0-2)",
                "nivel": "Básico",
            },
            {
                "num": 3,
                "titulo": "División con múltiples excepciones",
                "descripcion": "Maneja ValueError y ZeroDivisionError en división.",
                "modulo": "blocks.block12_excepciones",
                "funcion": "exercise_3",
                "resultado": "No se puede dividir entre cero\nOperación finalizada",
                "nivel": "Intermedio",
            },
        ],
    },
    {
        "id": 13,
        "titulo": "Decoradores",
        "icono": "🎨",
        "color": "fuchsia",
        "descripcion_corta": "Extiende funciones con decoradores para agregar comportamiento extra.",
        "introduccion": (
            "Los decoradores son funciones que envuelven a otras funciones para "
            "extender o modificar su comportamiento sin alterar su código. "
            "Se aplican con el símbolo @. Son muy usados para logging, validación, "
            "control de acceso y caché. Son un patrón avanzado pero muy poderoso."
        ),
        "conceptos": ["@decorator", "wraps", "Closure", "Funciones de orden superior", "Logging"],
        "ejercicios": [
            {
                "num": 1,
                "titulo": "Decorador de mensaje",
                "descripcion": "Crea un decorador que imprima 'Iniciando...' antes de la función.",
                "modulo": "blocks.block13_decoradores",
                "funcion": "exercise_1",
                "resultado": "Iniciando...\n¡Hola!\nFinalizado.",
                "nivel": "Avanzado",
            },
            {
                "num": 2,
                "titulo": "Validar positivo",
                "descripcion": "Decorador que verifica que el argumento sea positivo antes de calcular su cuadrado.",
                "modulo": "blocks.block13_decoradores",
                "funcion": "exercise_2",
                "resultado": "16\nEl número debe ser positivo",
                "nivel": "Avanzado",
            },
        ],
    },
    {
        "id": 14,
        "titulo": "Unpacking",
        "icono": "📦",
        "color": "sky",
        "descripcion_corta": "Desempaqueta iterables y combina diccionarios con * y **.",
        "introduccion": (
            "El unpacking permite asignar los elementos de un iterable a múltiples variables "
            "en una sola línea. Con * puedes capturar el 'resto' de elementos. "
            "Con ** puedes combinar diccionarios o pasar sus claves como argumentos con nombre. "
            "Es una característica muy pythónica y expresiva."
        ),
        "conceptos": ["Unpacking básico", "*args en asignación", "**kwargs", "Combinar dicts", "Swap"],
        "ejercicios": [
            {
                "num": 1,
                "titulo": "Unpacking de tupla",
                "descripcion": "Desempaqueta una tupla en variables individuales.",
                "modulo": "blocks.block14_unpacking",
                "funcion": "exercise_1",
                "resultado": "Ana tiene 22 años y vive en Quito\na=20, b=10",
                "nivel": "Intermedio",
            },
            {
                "num": 2,
                "titulo": "* para pasar args",
                "descripcion": "Usa *lista para pasar argumentos a una función.",
                "modulo": "blocks.block14_unpacking",
                "funcion": "exercise_2",
                "resultado": "6",
                "nivel": "Intermedio",
            },
            {
                "num": 3,
                "titulo": "Combinar diccionarios **",
                "descripcion": "Combina dos diccionarios usando ** en Python 3.9+.",
                "modulo": "blocks.block14_unpacking",
                "funcion": "exercise_3",
                "resultado": "{'nombre': 'Luis', 'edad': 30, 'ciudad': 'Lima', 'pais': 'Perú'}",
                "nivel": "Intermedio",
            },
        ],
    },
    {
        "id": 15,
        "titulo": "Funciones de Orden Superior",
        "icono": "🚀",
        "color": "emerald",
        "descripcion_corta": "Domina map(), filter() y reduce() para programación funcional.",
        "introduccion": (
            "Las funciones de orden superior son funciones que reciben otras funciones "
            "como argumento o las devuelven. map() aplica una función a cada elemento, "
            "filter() filtra elementos según una condición, y reduce() acumula un resultado. "
            "Son la base de la programación funcional en Python."
        ),
        "conceptos": ["map()", "filter()", "reduce()", "lambda", "Programación funcional"],
        "ejercicios": [
            {
                "num": 1,
                "titulo": "map() — Incrementar lista",
                "descripcion": "Usa map() para incrementar en 1 cada elemento de [2, 4, 6].",
                "modulo": "blocks.block15_funciones_superior",
                "funcion": "exercise_1",
                "resultado": "[3, 5, 7]",
                "nivel": "Intermedio",
            },
            {
                "num": 2,
                "titulo": "filter() — Filtrar mayores a 3",
                "descripcion": "Usa filter() para obtener los mayores a 3 de [1,2,3,4,5].",
                "modulo": "blocks.block15_funciones_superior",
                "funcion": "exercise_2",
                "resultado": "[4, 5]",
                "nivel": "Intermedio",
            },
            {
                "num": 3,
                "titulo": "reduce() — Multiplicar todo",
                "descripcion": "Usa reduce() para multiplicar todos los elementos de [1,2,3,4].",
                "modulo": "blocks.block15_funciones_superior",
                "funcion": "exercise_3",
                "resultado": "24",
                "nivel": "Avanzado",
            },
        ],
    },
    {
        "id": 16,
        "titulo": "Archivos y JSON",
        "icono": "💾",
        "color": "stone",
        "descripcion_corta": "Lee y escribe archivos de texto y datos JSON para persistencia.",
        "introduccion": (
            "Los archivos permiten persistir datos más allá de la ejecución del programa. "
            "Python hace que leer y escribir archivos sea muy sencillo con open(). "
            "JSON es un formato de datos ligero e universal. El módulo json de Python "
            "permite convertir entre diccionarios Python y strings JSON fácilmente."
        ),
        "conceptos": ["open()", "read()/write()", "with statement", "json.dumps()", "json.loads()", "Modos r/w/a"],
        "ejercicios": [
            {
                "num": 1,
                "titulo": "Escribir y leer archivo",
                "descripcion": "Escribe 'Python' en un archivo y léelo.",
                "modulo": "blocks.block16_archivos_json",
                "funcion": "exercise_1",
                "resultado": "Python",
                "nivel": "Básico",
            },
            {
                "num": 2,
                "titulo": "Guardar y cargar JSON",
                "descripcion": "Guarda {x:10, y:20} en JSON y vuelve a cargarlo.",
                "modulo": "blocks.block16_archivos_json",
                "funcion": "exercise_2",
                "resultado": "{'x': 10, 'y': 20}",
                "nivel": "Básico",
            },
            {
                "num": 3,
                "titulo": "Lista de usuarios en JSON",
                "descripcion": "Guarda 2 usuarios en JSON, carga y recorre con for.",
                "modulo": "blocks.block16_archivos_json",
                "funcion": "exercise_3",
                "resultado": "Ana\nLuis",
                "nivel": "Intermedio",
            },
        ],
    },
    {
        "id": 17,
        "titulo": "Mixins",
        "icono": "🧬",
        "color": "teal",
        "descripcion_corta": "Reutiliza comportamiento con Mixins: promedio, validación y exportación.",
        "introduccion": (
            "Un Mixin es una clase que provee métodos para ser reutilizados por otras clases "
            "mediante herencia múltiple, sin ser una clase base principal. "
            "Son ideales para agregar funcionalidades transversales como cálculo de promedios, "
            "validaciones o exportación de datos sin duplicar código."
        ),
        "conceptos": ["Herencia múltiple", "Mixin pattern", "PromedioMixin", "ValidaciónMixin", "ExportarMixin"],
        "ejercicios": [
            {
                "num": 1,
                "titulo": "PromedioMixin",
                "descripcion": "Mixin que calcula el promedio de una lista de notas.",
                "modulo": "blocks.block17_mixins",
                "funcion": "exercise_1",
                "resultado": "Mario: 8.50",
                "nivel": "Avanzado",
            },
            {
                "num": 2,
                "titulo": "ValidacionMixin",
                "descripcion": "Mixin que valida email y edad.",
                "modulo": "blocks.block17_mixins",
                "funcion": "exercise_2",
                "resultado": "True\nTrue",
                "nivel": "Avanzado",
            },
            {
                "num": 3,
                "titulo": "ExportarMixin",
                "descripcion": "Mixin que exporta datos de productos a JSON.",
                "modulo": "blocks.block17_mixins",
                "funcion": "exercise_3",
                "resultado": '{\n  "nombre": "Laptop",\n  "precio": 900\n}',
                "nivel": "Avanzado",
            },
        ],
    },
    # ── AQUÍ AGREGAS TUS NUEVOS BLOQUES ──────────────────────────────────────
    {
        "id": 18,
        "titulo": "Principios de POO y Conceptos Avanzados",
        "icono": "🏛️",
        "color": "violet",
        "descripcion_corta": "Abstracción, encapsulamiento, herencia, polimorfismo, properties y clases abstractas.",
        "introduccion": (
            "Los cuatro pilares de la POO son abstracción, encapsulamiento, herencia y polimorfismo. "
            "La abstracción oculta la complejidad interna mostrando solo lo esencial. "
            "El encapsulamiento protege los datos controlando el acceso con atributos privados (__). "
            "La herencia permite que una clase hija reutilice el código de la clase padre. "
            "El polimorfismo permite que objetos distintos respondan al mismo mensaje de formas diferentes. "
            "Las properties añaden getters/setters elegantes y las clases abstractas definen contratos obligatorios."
        ),
        "conceptos": ["Abstracción", "Encapsulamiento", "Herencia", "Polimorfismo", "@property", "ABC", "super()"],
        "ejercicios": [
            {
                "num": 1,
                "titulo": "Abstracción y encapsulamiento",
                "descripcion": "Crea la clase Cuenta con saldo privado (__saldo). Solo accesible con depositar() y ver_saldo().",
                "modulo": "blocks.block18_principios_poo",
                "funcion": "exercise_1",
                "resultado": "700\nCuenta de Daniel: $700\nError: no puedes acceder directamente al saldo",
                "nivel": "Intermedio",
            },
            {
                "num": 2,
                "titulo": "Herencia y polimorfismo",
                "descripcion": "Jerarquía Animal → Perro, Gato, Vaca. Cada uno con su sonido() propio.",
                "modulo": "blocks.block18_principios_poo",
                "funcion": "exercise_2",
                "resultado": "Rex hace: ¡Guau!\nMisi hace: ¡Miau!\nLola hace: ¡Muuu!",
                "nivel": "Intermedio",
            },
            {
                "num": 3,
                "titulo": "@property con setter validado",
                "descripcion": "Clase Producto con precio como @property. El setter valida que precio >= 0.",
                "modulo": "blocks.block18_principios_poo",
                "funcion": "exercise_3",
                "resultado": "Laptop: $900\n850\nError: El precio no puede ser negativo",
                "nivel": "Avanzado",
            },
            {
                "num": 4,
                "titulo": "Clases abstractas con ABC",
                "descripcion": "Define la clase abstracta Figura con area() y perimetro(). Impleméntala en Circulo y Rectangulo.",
                "modulo": "blocks.block18_principios_poo",
                "funcion": "exercise_4",
                "resultado": "Circulo → área=78.54, perímetro=31.42\nRectangulo → área=24.00, perímetro=20.00",
                "nivel": "Avanzado",
            },
        ],
    },
    {
        "id": 19,
        "titulo": "Relaciones UML en Código",
        "icono": "🔗",
        "color": "sky",
        "descripcion_corta": "Asociación, agregación, composición, herencia e interfaces modeladas en Python.",
        "introduccion": (
            "UML (Unified Modeling Language) permite modelar visualmente las relaciones entre clases. "
            "La asociación es el uso puntual de otra clase. "
            "La agregación indica que una clase contiene objetos externos que pueden existir independientemente. "
            "La composición indica que una clase crea y posee objetos internos que no existen sin ella. "
            "La herencia expresa especialización (ES-UN). "
            "Las interfaces, implementadas con ABC, definen contratos que obligan a implementar ciertos métodos."
        ),
        "conceptos": ["Asociación", "Agregación", "Composición", "Herencia UML", "Interfaz/ABC", "MRO", "super()"],
        "ejercicios": [
            {
                "num": 1,
                "titulo": "Asociación y agregación",
                "descripcion": "Crea Empresa, Persona y Departamento. Un Departamento agrega Personas (existen sin él).",
                "modulo": "blocks.block19_relaciones_uml",
                "funcion": "exercise_1",
                "resultado": "Empresa: TechCorp\nDpto: Tecnología\n  - Ana López (Desarrolladora)\n  - Luis Mora (QA)",
                "nivel": "Intermedio",
            },
            {
                "num": 2,
                "titulo": "Composición: Venta con DetalleVenta",
                "descripcion": "Venta crea sus propios DetalleVenta internamente. Si la venta se elimina, los detalles también.",
                "modulo": "blocks.block19_relaciones_uml",
                "funcion": "exercise_2",
                "resultado": "Venta #1001 — Cliente: Daniel Vera\n  Laptop x1 = $900\n  Mouse x2 = $50\n  TOTAL: $950",
                "nivel": "Avanzado",
            },
            {
                "num": 3,
                "titulo": "Sistema integrado con interfaz ICrud",
                "descripcion": "ICrud define el contrato. ClienteService lo implementa. Demuestra herencia, interfaz y composición juntos.",
                "modulo": "blocks.block19_relaciones_uml",
                "funcion": "exercise_3",
                "resultado": "✓ Creado: [1] Ana Gómez <ana@mail.com>\n✓ Creado: [2] Luis Vera <luis@mail.com>\n--- Lista ---\n  [1] Ana Gómez <ana@mail.com>\n  [2] Luis Vera <luis@mail.com>\n✓ Eliminado: Ana Gómez\n--- Tras eliminar ---\n  [2] Luis Vera <luis@mail.com>",
                "nivel": "Avanzado",
            },
        ],
    },
    # ── AQUÍ AGREGAS TUS NUEVOS BLOQUES ──────────────────────────────────────
    # Ejemplo para cuando te den un ejercicio en el examen:
    #
    # {
    #     "id": 18,
    #     "titulo": "Mi nuevo bloque",
    #     "icono": "🔥",
    #     "color": "blue",
    #     "descripcion_corta": "Descripción corta del bloque.",
    #     "introduccion": "Explicación detallada del tema...",
    #     "conceptos": ["Concepto1", "Concepto2"],
    #     "ejercicios": [
    #         {
    #             "num": 1,
    #             "titulo": "Nombre del ejercicio",
    #             "descripcion": "Qué hace el ejercicio.",
    #             "modulo": "blocks.block18_minuevobloque",  # ← tu archivo
    #             "funcion": "exercise_1",                  # ← tu función
    #             "resultado": "Salida esperada",
    #             "nivel": "Básico",
    #         },
    #     ],
    # },
]


def _cargar_codigos():
    """
    Rellena el campo 'codigo' de cada ejercicio.
    Prioridad:
      1. WEB_CODE_OVERRIDES[(bloque_id, ejercicio_num)] — versión web sin input()
      2. get_codigo() leyendo automáticamente blocks/block*.py
    """
    for bloque in bloques:
        for ej in bloque["ejercicios"]:
            if "codigo" not in ej:
                clave = (bloque["id"], ej["num"])
                if clave in WEB_CODE_OVERRIDES:
                    ej["codigo"] = WEB_CODE_OVERRIDES[clave].strip()
                else:
                    ej["codigo"] = get_codigo(ej["modulo"], ej["funcion"])


_cargar_codigos()
