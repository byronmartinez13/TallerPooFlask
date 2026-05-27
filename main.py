from menus.main_menu import MainMenu
from core.screen import limpiar


def main():
    limpiar()

    app = MainMenu()
    app.show()


if __name__ == "__main__":
    main()
