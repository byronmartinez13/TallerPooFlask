from menus.menu import Menu
from menus.block_menu import BlockMenu
from core.screen import limpiar


class MainMenu:
    def __init__(self):
        self.menu = Menu(
            "TALLER 1 POO",
            {
                "1": "Taller POO",
                "0": "Salir",
            },
        )

    def show(self):
        while True:
            self.menu.display()
            option = self.menu.get_option()

            if option == "0":
                print("Saliendo del sistema...")
                limpiar()
                break

            elif option == "1":
                guia_menu = GuiaPracticaMenu()
                guia_menu.show()



class GuiaPracticaMenu:
    """Menú con los 20 bloques de la guía práctica."""

    def __init__(self):
        self.menu = Menu(
            "Taller POO",
            {
                "1": "Bloque 0  - Introducción a la POO",
                "2": "Bloque 1  - Constructor",
                "3": "Bloque 2  - Variables y Tipos de Datos",
                "4": "Bloque 3  - Operadores",
                "5": "Bloque 4  - Entrada y Salida",
                "6": "Bloque 5  - Condicionales",
                "7": "Bloque 6  - Bucles",
                "8": "Bloque 7  - Funciones",
                "9": "Bloque 8  - Listas",
                "10": "Bloque 9  - Tuplas",
                "11": "Bloque 10 - Diccionarios",
                "12": "Bloque 11 - Conjuntos",
                "13": "Bloque 12 - Excepciones",
                "14": "Bloque 13 - Decoradores",
                "15": "Bloque 14 - Unpacking",
                "16": "Bloque 15 - Funciones de Orden Superior",
                "17": "Bloque 16 - Archivos y JSON",
                "18": "Bloque 17 - Mixins",
                "19": "Bloque 18 - Principios de POO y Conceptos Avanzados",
                "20": "Bloque 19 - Relaciones UML en Código",
                "0": "Volver",
            },
        )

    def show(self):
        while True:
            self.menu.display()
            option = self.menu.get_option()

            if option == "0":
                break

            block_number = int(option) - 1
            block_menu = BlockMenu(block_number)
            block_menu.show()
