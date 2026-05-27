from core.screen import dibujar

def start_message(function):
    def wrapper():
        dibujar("Iniciando...")
        function()
    return wrapper


def validate_positive(function):
    def wrapper(number):
        if number <= 0:
            dibujar("Error: El número debe ser positivo.")
            return None
        return function(number)
    return wrapper


def log(function):
    def wrapper(a, b):
        dibujar("Llamando función...")
        return function(a, b)
    return wrapper
