from core.screen import dibujar



class Person:
    def __init__(self, name, age):

        self.name = name
        self.age = age

    def show_information(self):

        dibujar(f"Nombre: {self.name}")
        dibujar(f"Edad: {self.age}")
