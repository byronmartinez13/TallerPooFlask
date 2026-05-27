# 🐍 Taller 01 - Programación Orientada a Objetos en Python

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python">
  <img src="https://img.shields.io/badge/Flask-Web-lightgrey?style=for-the-badge&logo=flask">
  <img src="https://img.shields.io/badge/POO-Programación_Orientada_a_Objetos-green?style=for-the-badge">
  <img src="https://img.shields.io/badge/Visual_Studio_Code-IDE-blue?style=for-the-badge&logo=visualstudiocode">
  <img src="https://img.shields.io/badge/Estado-En_Desarrollo-orange?style=for-the-badge">
</p>

---

# 📖 Descripción

Proyecto académico desarrollado para la asignatura de **Programación Orientada a Objetos**, utilizando el lenguaje de programación **Python** y el entorno de desarrollo **Visual Studio Code**.

El proyecto tiene **dos modos de uso**:

- **Terminal** — el proyecto original corre con `python main.py`, con menús interactivos y ejercicios por bloques.
- **Web** — una interfaz Flask muestra los mismos bloques y ejercicios en el navegador, con editor de código, ejecución real de Python (Pyodide) y quiz interactivo.

Ambos modos conviven en el mismo proyecto y comparten el mismo código de ejercicios.

---

# 🎯 Objetivos del Proyecto

✅ Aplicar Programación Orientada a Objetos  
✅ Implementar modularización en Python  
✅ Reutilizar código mediante clases y mixins  
✅ Organizar proyectos de forma profesional  
✅ Aplicar validaciones y manejo de errores  
✅ Exponer los ejercicios como página web interactiva con Flask

---

# 🛠️ Tecnologías Utilizadas

| Tecnología         | Uso                                      |
| ------------------ | ---------------------------------------- |
| Python 3           | Desarrollo principal                     |
| Flask              | Servidor web y rutas                     |
| Jinja2             | Templates HTML dinámicos                 |
| Pyodide            | Ejecución de Python real en el navegador |
| Visual Studio Code | Entorno de desarrollo                    |
| Git                | Control de versiones                     |
| GitHub             | Repositorio remoto                       |

---

# 📂 Estructura del Proyecto

```text
proyecto_final/
│
├── main.py                  ← Punto de entrada en terminal
├── run.py                   ← Punto de entrada para la web
│
├── blocks/                  ← Ejercicios por bloque (compartidos terminal y web)
│   ├── block0_intro_Poo.py
│   ├── block1_constructor.py
│   ├── block2_tipos_de_datos.py
│   ├── block3_operadores.py
│   ├── block4_entrada_y_salida.py
│   ├── block5_condicionales.py
│   ├── block6_bucless.py
│   ├── block7_funciones.py
│   ├── block8_listas.py
│   ├── block9_tuplas.py
│   ├── block10_diccionarios.py
│   ├── block11_sets.py
│   ├── block12_excepciones.py
│   ├── block13_decoradores.py
│   ├── block14_unpacking.py
│   ├── block15_funciones_superior.py
│   ├── block16_archivos_json.py
│   └── block17_mixins.py
│
├── models/                  ← Clases del dominio (Person, Product, Student...)
├── menus/                   ← Lógica de navegación en terminal
├── mixins/                  ← Mixins reutilizables (Average, Validation, Export)
├── utils/                   ← Helpers (validaciones, input, decoradores)
├── core/                    ← Utilidades de pantalla (dibujar, limpiar, pausar)
├── data/                    ← Archivos JSON y CSV de datos
│
└── app/                     ← Aplicación Flask (página web)
    ├── __init__.py          ← Factory create_app()
    ├── routes.py            ← Blueprint principal (ruta /)
    ├── data_bloques.py      ← Metadatos + lectura automática del código de blocks/
    ├── templates/           ← HTML (base, index, bloque, ejercicio)
    ├── static/css/          ← Estilos
    └── blueprints/
        └── bloques/
            └── routes.py    ← Rutas /bloque/<id> y /bloque/<id>/ejercicio/<num>
```

---

# 🔗 Cómo se conectan los bloques a la web

El archivo `app/data_bloques.py` actúa como puente entre el proyecto original y la interfaz web.

Para cada ejercicio se especifican el módulo y la función:

```python
{
    "num": 1,
    "titulo": "Operadores aritméticos",
    "modulo": "blocks.block3_operadores",   # ← archivo del proyecto original
    "funcion": "exercise_1",                # ← función dentro de ese archivo
    "resultado": "Suma: 24\nResta: 16...",
    "nivel": "Básico",
}
```

Al iniciar la aplicación, `data_bloques.py` usa `inspect.getsource()` para leer el código fuente de cada función automáticamente. Esto significa que **si modificas un ejercicio en `blocks/`, la web lo refleja sin tocar nada más.**

---

# ▶️ Ejecución del Proyecto

## Clonar el repositorio

```bash
git clone https://github.com/byronmartinez13/taller1POO
cd taller1POO
```

## Instalar dependencias

```bash
pip install flask
```

---

## Modo terminal

Igual que siempre, sin cambios:

```bash
python main.py
```

Navega por el menú para acceder a los bloques y ejercicios.

---

## Modo web

```bash
python run.py
```

Luego abre el navegador en `http://127.0.0.1:5000`

---

# 📚 Bloques del Taller

| Bloque | Tema                           | Nivel       |
| ------ | ------------------------------ | ----------- |
| 0      | Introducción a la POO          | Básico      |
| 1      | Constructor `__init__`         | Intermedio  |
| 2      | Tipos de Datos                 | Básico      |
| 3      | Operadores                     | Básico      |
| 4      | Entrada y Salida               | Básico      |
| 5      | Condicionales                  | Básico      |
| 6      | Bucles                         | Básico      |
| 7      | Funciones                      | Intermedio  |
| 8      | Listas                         | Básico      |
| 9      | Tuplas                         | Intermedio  |
| 10     | Diccionarios                   | Básico      |
| 11     | Sets (Conjuntos)               | Intermedio  |
| 12     | Excepciones                    | Intermedio  |
| 13     | Decoradores                    | Avanzado    |
| 14     | Unpacking                      | Intermedio  |
| 15     | Funciones de Orden Superior    | Avanzado    |
| 16     | Archivos y JSON                | Básico      |
| 17     | Mixins                         | Avanzado    |

---

# ➕ Agregar un nuevo bloque

### 1. Crea el archivo del bloque

```python
# blocks/block18_minuevobloque.py

def exercise_1():
    print("Mi ejercicio resuelto")

def exercise_2():
    print("Otro ejercicio")

def run_exercise(option):
    exercises = {"1": exercise_1, "2": exercise_2}
    fn = exercises.get(option)
    if fn:
        fn()
```

### 2. Regístralo en el menú de terminal

En `menus/main_menu.py` agrega la opción al menú de `GuiaPracticaMenu` y en `menus/block_menu.py` agrega el import y el `elif` correspondiente.

### 3. Agrégalo a `app/data_bloques.py`

```python
{
    "id": 18,
    "titulo": "Mi nuevo bloque",
    "icono": "🔥",
    "color": "blue",
    "descripcion_corta": "Descripción breve.",
    "introduccion": "Explicación detallada...",
    "conceptos": ["Concepto1", "Concepto2"],
    "ejercicios": [
        {
            "num": 1,
            "titulo": "Nombre del ejercicio",
            "descripcion": "Qué hace el ejercicio.",
            "modulo": "blocks.block18_minuevobloque",
            "funcion": "exercise_1",
            "resultado": "Mi ejercicio resuelto",
            "nivel": "Básico",
        },
    ],
},
```

El código se lee automáticamente — no hay que copiarlo manualmente.

---

# 🤖 Uso de Inteligencia Artificial

Durante el desarrollo del proyecto se utilizó **Claude (Anthropic)** como apoyo para:

- Migrar el proyecto original a una arquitectura Flask con Blueprints
- Implementar la lectura automática de código fuente con `inspect`
- Diseñar la interfaz web con editor Python, ejecución real (Pyodide) y quiz interactivo
- Resolver dudas sobre POO, modularización y buenas prácticas

---

# 💬 Ejemplos de Prompts Utilizados

## 🧠 Prompt 1

```text
Ayúdame a organizar un proyecto de Python usando Programación Orientada a Objetos con carpetas separadas para modelos, menús, utilidades y bloques.
```

---

## 🧠 Prompt 2

```text
Explícame cómo reutilizar menús dinámicos en Python usando clases.
```

---

## 🧠 Prompt 3

```text
¿Cómo puedo aplicar mixins en Python para reutilizar funcionalidades?
```

---

## 🧠 Prompt 4

```text
Ayúdame a mejorar la estructura de mi proyecto para que sea más profesional y modular.
```

---

## 🧠 Prompt 5

```text
Cómo conectar los archivos blocks/ al data_bloques para que el código
se lea automáticamente sin copiarlo manualmente.
```

---

## 🧠 Prompt 6

```text
Modifica el README para que se adapte a lo que se realizó ahora.
```

---

# 🌟 Características del Proyecto

✅ Proyecto original 100% funcional en terminal  
✅ Interfaz web con diseño dark mode profesional  
✅ Editor Python con ejecución real en el navegador (Pyodide)  
✅ Quiz interactivo por ejercicio  
✅ Tooltips de conceptos clave  
✅ Código leído automáticamente desde `blocks/`  
✅ Agregar un nuevo bloque actualiza terminal y web a la vez  
✅ Arquitectura Flask con Blueprints siguiendo buenas prácticas  
✅ Navegación entre bloques y ejercicios  

---

# 👥 Equipo de Desarrollo

| Nombre                     | Semestre    |
| -------------------------- | ----------- |
| Vera Paredes Daniel        | Profesor     |
| Delgado Zambrano Alexy     | 4to semestre |
| Gines Moncada Brithany     | 4to semestre |
| López Herrera Ashley       | 4to semestre |
| Martínez López Byron       | 4to semestre |
| Moreira Intriago Diego     | 4to semestre |
| Quizhpi Landi Andy         | 4to semestre |

---

# ⭐ Recomendación

Si el proyecto te resulta interesante, puedes darle una ⭐ al repositorio para apoyar el trabajo realizado.
