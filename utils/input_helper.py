
from core.screen import _cinput_con_error


def read_integer(message):

    return _cinput_con_error(
        message,
        int,
        "Debe ingresar un número entero válido.",
    )


def read_float(message):

    return _cinput_con_error(
        message,
        float,
        "Debe ingresar un número decimal válido (use punto).",
    )


def read_positive_int(message):
    def validar(valor):
        num = int(valor)
        if num < 0:
            raise ValueError("número negativo")
        return num

    return _cinput_con_error(
        message,
        validar,
        "Debe ingresar un número entero positivo.",
    )


def read_numbers_list(message):
    """
    Solicita una lista de números separados por comas.
    """
    def validar(valor):
        try:
            numeros = [float(x.strip()) for x in valor.split(",")]
            if len(numeros) == 0:
                raise ValueError
            return numeros
        except:
            raise ValueError("formato inválido")

    return _cinput_con_error(
        message,
        validar,
        "Error: Ingrese números separados por comas (ej: 10,20,30)",
    )


def validar_nota(valor):
    nota = float(valor)
    if nota < 0 or nota > 100:
        raise ValueError("La nota debe estar entre 0 y 100")
    return nota


def read_nota(mensaje):

    return _cinput_con_error(
        mensaje,
        validar_nota,
        "Error: La calificación debe estar entre 0 y 100."
    )


def validar_entero_positivo(valor):

    num = int(valor)
    if num < 0:
        raise ValueError("Debe ingresar un número positivo")
    return num


def validar_numero(valor):

    return float(valor)


def read_numbers_list(mensaje):

    def validar_lista(valor):
        try:
            numeros = [float(x.strip()) for x in valor.split(",")]
            if len(numeros) == 0:
                raise ValueError
            return numeros
        except:
            raise ValueError("Debe ingresar números separados por comas")

    return _cinput_con_error(
        mensaje,
        validar_lista,
        "Error: Ingrese números separados por comas (ej: 10,20,30)"
    )


def read_any_number(mensaje):

    return _cinput_con_error(
        mensaje,
        validar_numero,
        "Error: Debe ingresar un número válido (use punto para decimales)."
    )


def validar_numeros_lista(valor):

    try:
        numeros = []
        for x in valor.split(","):
            x_clean = x.strip()
            if x_clean:  # Si no está vacío
                numeros.append(float(x_clean))
        if len(numeros) == 0:
            raise ValueError
        return numeros
    except ValueError:
        raise ValueError("Solo se permiten números")


def validar_elementos_lista(valor):

    elementos = [x.strip() for x in valor.split(",") if x.strip()]
    if len(elementos) == 0:
        raise ValueError("Debe ingresar al menos un elemento")
    return elementos


def read_elements_list(mensaje):

    return _cinput_con_error(
        mensaje,
        validar_elementos_lista,
        "Error: Debe ingresar al menos un elemento. Ejemplo: pera,manzana,uva"
    )



def read_name(mensaje):
    return _cinput_con_error(
        mensaje,
        validar_sin_numeros,
        "Error: El nombre solo puede contener letras y espacios"
    )


def read_age(mensaje):
    return _cinput_con_error(
        mensaje,
        validar_solo_numeros_edad,
        "Error: Debe ingresar una edad válida (0-120 años)"
    )


def read_city(mensaje):
    return _cinput_con_error(
        mensaje,
        validar_ciudad,
        "Error: La ciudad solo puede contener letras y espacios"
    )


def read_profession(mensaje):
    return _cinput_con_error(
        mensaje,
        validar_solo_letras,
        "Error: La profesión solo puede contener letras y espacios"
    )


def read_salary(mensaje):
    return _cinput_con_error(
        mensaje,
        validar_salario,
        "Error: Debe ingresar un salario válido (número positivo)"
    )


def read_country(mensaje):
    return _cinput_con_error(
        mensaje,
        validar_solo_letras_sin_espacios,
        "Error: El país solo puede contener letras (sin espacios)"
    )


def validar_solo_letras(valor):
    if not valor or not all(c.isalpha() or c.isspace() for c in valor):
        raise ValueError("Solo se permiten letras y espacios")
    return valor.strip()


def validar_solo_numeros_edad(valor):
    try:
        edad = int(valor)
        if edad < 0 or edad > 120:
            raise ValueError("La edad debe estar entre 0 y 120 años")
        return edad
    except ValueError:
        raise ValueError("Debe ingresar un número entero")


def validar_ciudad(valor):

    if not valor or not all(c.isalpha() or c.isspace() for c in valor):
        raise ValueError("Solo se permiten letras y espacios")
    return valor.strip()


def validar_sin_numeros(valor):

    if any(c.isdigit() for c in valor):
        raise ValueError("No se permiten números")
    if not valor.strip():
        raise ValueError("No puede estar vacío")
    return valor.strip()


def validar_salario(valor):
    try:
        salario = float(valor)
        if salario < 0:
            raise ValueError("El salario no puede ser negativo")
        return salario
    except ValueError:
        raise ValueError("Debe ingresar un número válido")


def validar_solo_letras_sin_espacios(valor):
    if not valor or not all(c.isalpha() for c in valor):
        raise ValueError("Solo se permiten letras (sin espacios)")
    return valor.strip()


def validar_elementos_conjunto(valor):
    elementos = [x.strip() for x in valor.split(",") if x.strip()]
    if len(elementos) == 0:
        raise ValueError("Debe ingresar al menos un elemento")
    return elementos


def read_set_elements(mensaje):
    return _cinput_con_error(
        mensaje,
        validar_elementos_conjunto,
        "Error: Debe ingresar al menos un elemento. Ejemplo: 1,2,3 o rojo,azul,verde"
    )


def convertir_a_conjunto(elementos):
    conjunto = set()
    for e in elementos:
        try:
            conjunto.add(int(e))
        except ValueError:
            try:
                conjunto.add(float(e))
            except ValueError:
                conjunto.add(e)
    return conjunto


def validar_entero(valor):
    try:
        return int(valor)
    except ValueError:
        raise ValueError("Debe ingresar un número entero")


def validar_entero_no_cero(valor):
    num = validar_entero(valor)
    if num == 0:
        raise ValueError("El divisor no puede ser cero")
    return num


def read_integer_validado(mensaje):

    return _cinput_con_error(
        mensaje,
        validar_entero,
        "Error: Debe ingresar un número entero."
    )


def read_divisor_validado(mensaje):
    return _cinput_con_error(
        mensaje,
        validar_entero_no_cero,
        "Error: Debe ingresar un número entero (no puede ser cero)."
    )


def validar_numero_positivo(valor):
    try:
        num = float(valor)
        if num <= 0:
            raise ValueError("El número debe ser positivo")
        return num
    except ValueError:
        raise ValueError("Debe ingresar un número válido")


def read_positive_number(mensaje):
    return _cinput_con_error(
        mensaje,
        validar_numero_positivo,
        "Error: Debe ingresar un número positivo."
    )


def validar_email(valor):

    email = valor.strip()
    if "@" not in email:
        raise ValueError("El email debe contener @")
    if not email.endswith(".com"):
        raise ValueError("El email debe terminar en .com")
    if " " in email:
        raise ValueError("El email no puede contener espacios")
    return email


def validar_precio(valor):
    """
    Valida que el precio sea un número positivo.
    """
    try:
        precio = float(valor)
        if precio <= 0:
            raise ValueError("El precio debe ser mayor que cero")
        return precio
    except ValueError:
        raise ValueError("Debe ingresar un número válido")


def validar_notas(valor):
    try:
        notas = [float(x.strip()) for x in valor.split(",") if x.strip()]
        if len(notas) == 0:
            raise ValueError("Debe ingresar al menos una nota")
        return notas
    except ValueError:
        raise ValueError("Solo se permiten números. Ejemplo: 8,9,10")


def read_email(mensaje):
    """Solicita un email válido."""
    return _cinput_con_error(
        mensaje,
        validar_email,
        "Error: El email debe tener @ y terminar en .com"
    )


def read_price(mensaje):
    """Solicita un precio válido."""
    return _cinput_con_error(
        mensaje,
        validar_precio,
        "Error: Debe ingresar un precio válido (número positivo)"
    )


def read_grades(mensaje):
    """Solicita notas válidas."""
    return _cinput_con_error(
        mensaje,
        validar_notas,
        "Error: Debe ingresar números separados por comas. Ejemplo: 8,9,10"
    )


def validate_code(valor):

    Code = valor.strip()
    if "P00" not in Code:
        raise ValueError("El Código debe tener el formato P00")
    return Code


def read_code(mensaje):

    return _cinput_con_error(
        mensaje,
        validate_code,
        "Error: El Código debe tener el formato P00"
    )


def validate_resp(valor):
    resp = valor.strip().lower()  
    
    if resp not in ["s", "n"]:
        raise ValueError("Ingrese s para aceptar o n para rechazar")
    
    return resp


def read_resp(mensaje):

    return _cinput_con_error(
        mensaje,
        validate_resp,
        "Ingrese ""s"" para aceptar o ""n"" para rechazar"
    )
def validate_xy(valor):
    # 1. Limpiar espacios y verificar si está vacío (para permitir salir con Enter)
    resp = valor.strip()
    if resp == "":
        return resp

    # 2. Validar que exista la coma
    if "," not in resp:
        raise ValueError("Debe usar una coma para separar (x,y)")

    # 3. Validar que sean exactamente dos partes
    partes = resp.split(",")
    if len(partes) != 2:
        raise ValueError("Ingrese solo dos valores (x,y)")

    # 4. Validar que ambos sean números
    try:
        float(partes[0].strip())
        float(partes[1].strip())
    except ValueError:
        raise ValueError("Ambos valores deben ser números")

    return resp

def read_coordinate(mensaje):
    return _cinput_con_error(
        mensaje,
        validate_xy,
        "Formato incorrecto. Use: numero, numero"
    )