import json
from pathlib import Path


class ExportMixin:
    """Mixin para exportar datos."""

    # Ruta base del proyecto
    BASE_DIR = Path(__file__).resolve().parent.parent

    # Carpeta data
    DATA_DIR = BASE_DIR / "data"

    def export_json(self, data, filename="export.json"):
        """Exporta datos a formato JSON."""

        # Crear carpeta data si no existe
        self.DATA_DIR.mkdir(exist_ok=True)

        # Ruta completa
        filepath = self.DATA_DIR / filename

        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

        return f"Datos exportados a {filename}"

    def export_csv(self, data, filename="export.csv"):
        """Exporta datos a formato CSV."""

        if not data:
            return "No hay datos para exportar"

        # Crear carpeta data si no existe
        self.DATA_DIR.mkdir(exist_ok=True)

        # Ruta completa
        filepath = self.DATA_DIR / filename

        # Obtener cabeceras
        headers = list(data[0].keys())

        with open(filepath, "w", encoding="utf-8") as f:

            # Escribir cabeceras
            f.write(",".join(headers) + "\n")

            # Escribir filas
            for item in data:
                row = [str(item.get(h, "")) for h in headers]
                f.write(",".join(row) + "\n")

        return f"Datos exportados a {filename}"
