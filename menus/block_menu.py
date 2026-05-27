from menus.menu import Menu
from core.screen import titulo, fin_menu, pausa, limpiar
from blocks.block0_intro_Poo import run_exercise as block0
from blocks.block1_constructor import run_exercise as block1
from blocks.block2_tipos_de_datos import run_exercise as block2
from blocks.block3_operadores import run_exercise as block3
from blocks.block4_entrada_y_salida import run_exercise as block4
from blocks.block5_condicionales import run_exercise as block5
from blocks.block6_bucless import run_exercise as block6
from blocks.block7_funciones import run_exercise as block7
from blocks.block8_listas import run_exercise as block8
from blocks.block9_tuplas import run_exercise as block9
from blocks.block10_diccionarios import run_exercise as block10
from blocks.block11_sets import run_exercise as block11
from blocks.block12_excepciones import run_exercise as block12
from blocks.block13_decoradores import run_exercise as block13
from blocks.block14_unpacking import run_exercise as block14
from blocks.block15_funciones_superior import run_exercise as block15
from blocks.block16_archivos_json import run_exercise as block16
from blocks.block17_mixins import run_exercise as block17
from blocks.block18_principios_poo import run_exercise as block18
from blocks.block19_relaciones_uml import run_exercise as block19


class BlockMenu:
    def __init__(self, block_number):

        self.block_number = block_number

        self.menu = Menu(
            f"BLOQUE {block_number}",
            {
                "1": "Ejercicio 1",
                "2": "Ejercicio 2",
                "3": "Ejercicio 3",
                "4": "Práctica IA",
                "0": "Volver",
            },
        )

    def show(self):

        while True:
            self.menu.display()

            option = self.menu.get_option()

            if option == "0":
                break

            self.execute(option)

    def execute(self, option):

        if self.block_number == 0:
            limpiar()
            titulo(f"Ejercicio {option}")
            block0(option)
            fin_menu()
            pausa()

        elif self.block_number == 1:
            limpiar()
            titulo(f"Ejercicio {option}")
            block1(option)
            fin_menu()
            pausa()

        elif self.block_number == 2:
            limpiar()
            titulo(f"Ejercicio {option}")
            block2(option)
            fin_menu()
            pausa()

        elif self.block_number == 3:
            limpiar()
            titulo(f"Ejercicio {option}")
            block3(option)
            fin_menu()
            pausa()

        elif self.block_number == 4:
            limpiar()
            titulo(f"Ejercicio {option}")
            block4(option)
            fin_menu()
            pausa()

        elif self.block_number == 5:
            limpiar()
            titulo(f"Ejercicio {option}")
            block5(option)
            fin_menu()
            pausa()

        elif self.block_number == 6:
            limpiar()
            titulo(f"Ejercicio {option}")
            block6(option)
            fin_menu()
            pausa()

        elif self.block_number == 7:
            limpiar()
            titulo(f"Ejercicio {option}")
            block7(option)
            fin_menu()
            pausa()

        elif self.block_number == 8:
            limpiar()
            titulo(f"Ejercicio {option}")
            block8(option)
            fin_menu()
            pausa()

        elif self.block_number == 9:
            limpiar()
            titulo(f"Ejercicio {option}")
            block9(option)
            fin_menu()
            pausa()

        elif self.block_number == 10:
            limpiar()
            titulo(f"Ejercicio {option}")
            block10(option)
            fin_menu()
            pausa()

        elif self.block_number == 11:
            limpiar()
            titulo(f"Ejercicio {option}")
            block11(option)
            fin_menu()
            pausa()

        elif self.block_number == 12:
            limpiar()
            titulo(f"Ejercicio {option}")
            block12(option)
            fin_menu()
            pausa()

        elif self.block_number == 13:
            limpiar()
            titulo(f"Ejercicio {option}")
            block13(option)
            fin_menu()
            pausa()

        elif self.block_number == 14:
            limpiar()
            titulo(f"Ejercicio {option}")
            block14(option)
            fin_menu()
            pausa()

        elif self.block_number == 15:
            limpiar()
            titulo(f"Ejercicio {option}")
            block15(option)
            fin_menu()
            pausa()

        elif self.block_number == 16:
            limpiar()
            titulo(f"Ejercicio {option}")
            block16(option)
            fin_menu()
            pausa()

        elif self.block_number == 17:
            limpiar()
            titulo(f"Ejercicio {option}")
            block17(option)
            fin_menu()
            pausa()

        elif self.block_number == 18:
            limpiar()
            titulo(f"Ejercicio {option}")
            block18(option)
            fin_menu()
            pausa()

        elif self.block_number == 19:
            limpiar()
            titulo(f"Ejercicio {option}")
            block19(option)
            fin_menu()
            pausa()

        else:
            print("Bloque aún no implementado.")
