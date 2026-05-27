"""
Block 18 - Principios de POO y Conceptos Avanzados.
 1. Abstracción y encapsulamiento: clase Cuenta con saldo privado (__saldo).
 2. Herencia y polimorfismo: jerarquía Animal → Perro, Gato, Vaca.
 3. @property con setter validado: clase Producto con precio como property.
 4. Clases abstractas con ABC: Figura → Circulo y Rectangulo.
"""

from core.screen import dibujar


def exercise_1():
    class Cuenta:
        def __init__(self, titular):
            self.titular = titular
            self.__saldo = 0          # atributo PRIVADO

        def depositar(self, valor):
            if valor <= 0:
                raise ValueError("El valor debe ser positivo")
            self.__saldo += valor

        def ver_saldo(self):
            return self.__saldo

        def __str__(self):
            return f"Cuenta de {self.titular}: ${self.__saldo}"

    cuenta = Cuenta("Daniel")
    cuenta.depositar(500)
    cuenta.depositar(200)
    dibujar(str(cuenta.ver_saldo()))   # 700
    dibujar(str(cuenta))               # Cuenta de Daniel: $700

    try:
        print(cuenta.__saldo)          # AttributeError
    except AttributeError:
        dibujar("Error: no puedes acceder directamente al saldo")


def exercise_2():
    class Animal:
        def __init__(self, nombre):
            self.nombre = nombre

        def sonido(self):
            return "..."

        def describir(self):
            return f"{self.nombre} hace: {self.sonido()}"

    class Perro(Animal):
        def sonido(self):
            return "¡Guau!"

    class Gato(Animal):
        def sonido(self):
            return "¡Miau!"

    class Vaca(Animal):
        def sonido(self):
            return "¡Muuu!"

    animales = [Perro("Rex"), Gato("Misi"), Vaca("Lola")]
    for a in animales:
        dibujar(a.describir())


def exercise_3():
    class Producto:
        def __init__(self, nombre, precio):
            self.nombre = nombre
            self.precio = precio      # llama al setter

        @property
        def precio(self):
            return self.__precio

        @precio.setter
        def precio(self, valor):
            if valor < 0:
                raise ValueError("El precio no puede ser negativo")
            self.__precio = valor

        def __str__(self):
            return f"{self.nombre}: ${self.__precio}"

    p = Producto("Laptop", 900)
    dibujar(str(p))          # Laptop: $900
    p.precio = 850
    dibujar(str(p.precio))   # 850

    try:
        p.precio = -10
    except ValueError as e:
        dibujar(f"Error: {e}")


def exercise_4():
    from abc import ABC, abstractmethod
    import math

    class Figura(ABC):
        @abstractmethod
        def area(self):
            pass

        @abstractmethod
        def perimetro(self):
            pass

        def describir(self):
            return f"{type(self).__name__} → área={self.area():.2f}, perímetro={self.perimetro():.2f}"

    class Circulo(Figura):
        def __init__(self, radio):
            self.radio = radio

        def area(self):
            return math.pi * self.radio ** 2

        def perimetro(self):
            return 2 * math.pi * self.radio

    class Rectangulo(Figura):
        def __init__(self, ancho, alto):
            self.ancho = ancho
            self.alto = alto

        def area(self):
            return self.ancho * self.alto

        def perimetro(self):
            return 2 * (self.ancho + self.alto)

    figuras = [Circulo(5), Rectangulo(4, 6)]
    for f in figuras:
        dibujar(f.describir())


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
