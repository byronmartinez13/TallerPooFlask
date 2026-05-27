from core.screen import dibujar


class Product:

    def __init__(self, code, name, price):

        if price < 0:
            raise ValueError("El precio no puede ser negativo.")
        self.code = code
        self.name = name
        self.price = price

    def show_information(self):

        dibujar(f"  Código: {self.code}")
        dibujar(f"  Nombre: {self.name}")
        dibujar(f"  Precio: ${self.price}")
