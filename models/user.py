from mixins.validation_mixin import ValidationMixin
from core.screen import dibujar

class User(ValidationMixin):
    """Clase Usuario que usa ValidationMixin."""

    def __init__(self, email, age):
        self.email = email
        self.age = age

    def register(self):
        """Registra el usuario si las validaciones son correctas."""
        valid_email = self.validate_email(self.email)
        valid_age = self.validate_age(self.age)
        
        if valid_email and valid_age:
            dibujar("  ✓ USUARIO VÁLIDO")
            dibujar(f"    Email: {self.email}")
            dibujar(f"    Edad: {self.age}")
            return True
        else:
            dibujar("  ✗ USUARIO INVÁLIDO")
            if not valid_email:
                dibujar("    • Email inválido (debe tener @ y .com)")
            if not valid_age:
                dibujar("    • Edad inválida (debe ser mayor o igual a 18)")
            return False