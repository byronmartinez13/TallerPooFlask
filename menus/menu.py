from core.screen import titulo, dibujarMenu, fin_menu, limpiar, _cinput_con_error


class Menu:
    def __init__(self, title, options):
        self.title = title
        self.options = options

    def display(self):
        limpiar()

        y = 3

        titulo(self.title)

        y += 2

        for key, value in self.options.items():
            dibujarMenu(key, value, y)
            y += 1

        fin_menu(y)

    def get_option(self):
        def validar(valor):
            if valor not in self.options:
                raise ValueError
            return valor

        return _cinput_con_error(
            "Seleccione una opción: ",
            validar,
            "Opción inválida. Intente nuevamente.",
        )
