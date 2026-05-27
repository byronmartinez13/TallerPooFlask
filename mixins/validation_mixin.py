class ValidationMixin:
    """Mixin para validaciones."""

    def validate_email(self, email):
        """Valida que el email tenga formato correcto."""
        return "@" in email and ".com" in email

    def validate_age(self, age):
        """Valida que la edad sea mayor o igual a 18."""
        return age >= 18