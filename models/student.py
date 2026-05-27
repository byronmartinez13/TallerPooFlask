from core.screen import dibujar
from mixins.average_mixin import AverageMixin # Importamos el mixin aquí

class Student(AverageMixin): # Le añadimos el Mixin a la clase base

    def __init__(self, name, grades=None):
        self.name = name
        self.grades = grades if grades is not None else []

    @classmethod
    def from_dictionary(cls, data):
        return cls(data["name"], data.get("grades", []))

    def show_information(self):
        dibujar(f"  Nombre: {self.name}")
        dibujar(f"  Notas: {self.grades}")

    # Añadimos este método que antes tenías suelto en el bloque 17
    def show_average(self):
        """Muestra el promedio del estudiante usando el Mixin."""
        average = self.calculate_average(self.grades)
        dibujar(f"  • Estudiante: {self.name}")
        dibujar(f"  • Notas: {self.grades}")
        dibujar(f"  • Promedio: {average:.2f}")
        return average
