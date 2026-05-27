"""
Block 16 - Files and JSON.
1. Escribe "Python" en un archivo y léelo.
 ✓ f.write("Python\n"); print(f.read())
 2. Guarda {"x":10, "y":20} en JSON y vuelve a cargarlo.
 3. Guarda una lista de 2 usuarios en JSON, carga y recorre con for.
 ✓ for u in data: print(u["nombre"])
"""

import json
from core.screen import dibujar


def exercise_1():
    with open("python.txt", "w", encoding="utf-8") as file:
        file.write("Python")

    with open("python.txt", "r", encoding="utf-8") as file:
        dibujar(f"{file.read()}")


def exercise_2():
    coordinates = {"x": 10, "y": 20}

    with open("data/coordinates.json", "w", encoding="utf-8") as file:
        json.dump(coordinates, file, indent=4)

    with open("data/coordinates.json", "r", encoding="utf-8") as file:
        loaded_data = json.load(file)

    dibujar(f"{loaded_data}")


def exercise_3():
    users = [{"name": "Byron", "age": 24}, {"name": "Melissa", "age": 26}]

    with open("data/users.json", "w", encoding="utf-8") as file:
        json.dump(users, file, indent=4)

    with open("data/users.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    for user in data:
        dibujar(f"{user['name']}")


def exercise_4():
    with open("python.txt", "w", encoding="utf-8") as file:
        file.write("Hello MSC. Vera")

    with open("python.txt", "r", encoding="utf-8") as file:
        dibujar(f"{file.read()}")


def run_exercise(option):
    exercises = {"1": exercise_1, "2": exercise_2,
                 "3": exercise_3, "4": exercise_4}

    selected_exercise = exercises.get(option)

    if selected_exercise:
        selected_exercise()

    else:
        print("Ejercicio no válido.")
