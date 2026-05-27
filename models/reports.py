import os
from mixins.export_mixin import ExportMixin
from core.screen import dibujar

# Obtener la ruta base del proyecto (un nivel arriba de 'models')
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "Taller 1", "data")


class Report(ExportMixin):
    def __init__(self, products):
        self.products = products

    def show_products(self):
        dibujar(" PRODUCTOS INGRESADOS:")
        for i, product in enumerate(self.products, 1):
            dibujar(
                f"  {i}. {product['nombre']} - ${product['precio']} - {product['categoria']}")

    def export_all(self):
        # Asegurar que la carpeta 'data' existe
        os.makedirs(DATA_DIR, exist_ok=True)

        # Crear rutas completas y seguras
        json_path = os.path.join("productos.json")
        csv_path = os.path.join("productos.csv")

        json_result = self.export_json(self.products, json_path)
        csv_result = self.export_csv(self.products, csv_path)

        dibujar(f"  • {json_result}")
        dibujar(f"  • {csv_result}")


class StudentReport(ExportMixin):
    def __init__(self, students):
        self.students = students

    def show_students(self):
        dibujar("📌 ESTUDIANTES INGRESADOS:")
        for i, student in enumerate(self.students, 1):
            promedio = sum(student["notas"]) / \
                len(student["notas"]) if student["notas"] else 0
            dibujar(
                f"  {i}. {student['nombre']} - Notas: {student['notas']} - Promedio: {promedio:.2f}")

    def export_all(self):
        os.makedirs(DATA_DIR, exist_ok=True)

        json_path = os.path.join( "estudiantes.json")
        csv_path = os.path.join( "estudiantes.csv")

        json_result = self.export_json(self.students, json_path)
        csv_result = self.export_csv(self.students, csv_path)

        dibujar(f"  • {json_result}")
        dibujar(f"  • {csv_result}")
