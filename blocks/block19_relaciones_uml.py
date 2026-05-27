"""
Block 19 - Relaciones UML en Código.
 1. Asociación y agregación: Empresa, Persona y Departamento.
 2. Composición: Venta crea sus propios DetalleVenta internamente.
 3. Sistema integrado con interfaz ICrud: herencia, interfaz y composición juntos.
"""

from core.screen import dibujar


def exercise_1():
    class Persona:
        def __init__(self, nombre, rol):
            self.nombre = nombre
            self.rol = rol

        def __str__(self):
            return f"{self.nombre} ({self.rol})"

    class Departamento:
        """AGREGACIÓN: contiene Personas que existen independientemente."""
        def __init__(self, nombre):
            self.nombre = nombre
            self.miembros = []        # personas externas

        def agregar(self, persona):
            self.miembros.append(persona)

        def listar(self):
            dibujar(f"Dpto: {self.nombre}")
            for p in self.miembros:
                dibujar(f"  - {p}")

    class Empresa:
        """ASOCIACIÓN: usa Departamento sin poseerlo."""
        def __init__(self, nombre):
            self.nombre = nombre

        def presentar(self, depto):
            dibujar(f"Empresa: {self.nombre}")
            depto.listar()

    # Las personas existen antes del departamento
    ana  = Persona("Ana López", "Desarrolladora")
    luis = Persona("Luis Mora", "QA")

    dpto = Departamento("Tecnología")
    dpto.agregar(ana)
    dpto.agregar(luis)

    emp = Empresa("TechCorp")
    emp.presentar(dpto)


def exercise_2():
    class Producto:
        def __init__(self, codigo, nombre, precio):
            self.codigo = codigo
            self.nombre = nombre
            self.precio = precio

    class DetalleVenta:
        """Creado y poseído por Venta → COMPOSICIÓN."""
        def __init__(self, producto, cantidad):
            self.producto = producto
            self.cantidad = cantidad

        def subtotal(self):
            return self.producto.precio * self.cantidad

        def __str__(self):
            return (f"  {self.producto.nombre} x{self.cantidad}"
                    f" = ${self.subtotal()}")

    class Venta:
        def __init__(self, numero, cliente):
            self.numero = numero
            self.cliente = cliente
            self.detalles = []        # COMPOSICIÓN

        def agregar(self, producto, cantidad):
            # Venta CREA el DetalleVenta internamente
            self.detalles.append(DetalleVenta(producto, cantidad))

        def total(self):
            return sum(d.subtotal() for d in self.detalles)

        def mostrar(self):
            dibujar(f"Venta #{self.numero} — Cliente: {self.cliente}")
            for d in self.detalles:
                dibujar(str(d))
            dibujar(f"  TOTAL: ${self.total()}")

    p1 = Producto("P01", "Laptop", 900)
    p2 = Producto("P02", "Mouse",   25)

    v = Venta(1001, "Daniel Vera")
    v.agregar(p1, 1)
    v.agregar(p2, 2)
    v.mostrar()


def exercise_3():
    from abc import ABC, abstractmethod

    class ICrud(ABC):
        """Interfaz: contrato que obliga a implementar CRUD."""
        @abstractmethod
        def crear(self, datos): pass
        @abstractmethod
        def listar(self): pass
        @abstractmethod
        def eliminar(self, id_): pass

    class Persona:
        def __init__(self, id_, nombre):
            self.id_ = id_
            self.nombre = nombre

    class Cliente(Persona):           # HERENCIA
        def __init__(self, id_, nombre, correo):
            super().__init__(id_, nombre)
            self.correo = correo

        def __str__(self):
            return f"[{self.id_}] {self.nombre} <{self.correo}>"

    class ClienteService(ICrud):      # INTERFAZ
        def __init__(self):
            self._repo = {}           # COMPOSICIÓN interna

        def crear(self, datos):
            c = Cliente(**datos)
            self._repo[c.id_] = c
            dibujar(f"✓ Creado: {c}")

        def listar(self):
            if not self._repo:
                dibujar("Sin registros.")
                return
            for c in self._repo.values():
                dibujar(f"  {c}")

        def eliminar(self, id_):
            if id_ in self._repo:
                dibujar(f"✓ Eliminado: {self._repo.pop(id_).nombre}")
            else:
                dibujar("No encontrado")

    svc = ClienteService()
    svc.crear({"id_": 1, "nombre": "Ana Gómez",  "correo": "ana@mail.com"})
    svc.crear({"id_": 2, "nombre": "Luis Vera",   "correo": "luis@mail.com"})
    dibujar("--- Lista ---")
    svc.listar()
    svc.eliminar(1)
    dibujar("--- Tras eliminar ---")
    svc.listar()


def run_exercise(option):
    exercises = {
        "1": exercise_1,
        "2": exercise_2,
        "3": exercise_3,
    }

    selected_exercise = exercises.get(option)

    if selected_exercise:
        selected_exercise()
    else:
        dibujar("Ejercicio no válido.")
