from core.screen import dibujar
from models.person import Person

"""
Block 0 - Introducción a la POO

Este bloque contiene
 1. Identifica 5 clases para modelar un sistema de biblioteca.
 2. Crea la clase Persona con nombre y edad. Instancia 3 objetos diferentes.
 3. Explica con tus palabras la diferencia entre clase y objeto.
"""


def exercise_1():
    library_classes = ["libro", "usuario", "genero", "Autor", "préstamo"]

    dibujar("Clases para un sistema de biblioteca:")

    for item in library_classes:
        dibujar(item)


def exercise_2():
    person_1 = Person("Saul", 10)
    person_2 = Person("Clara", 18)
    person_3 = Person("Jacinto", 20)

    people = [person_1, person_2, person_3]

    dibujar("Objetos creados:")

    for person in people:
        person.show_information()
        dibujar("")


def exercise_3():
    dibujar("Diferencia entre Clase y Objeto")
    dibujar("")
    dibujar("Clase:")
    dibujar("Es un molde que define atributos y métodos.")
    dibujar("")
    dibujar("Objeto:")
    dibujar("Es una instancia creada a partir")
    dibujar("de una clase.")


def run_exercise(option):

    exercises = {"1": exercise_1, "2": exercise_2, "3": exercise_3}

    selected_exercise = exercises.get(option)

    if selected_exercise:
        selected_exercise()

    else:
        print("Ejercicio no válido.")
