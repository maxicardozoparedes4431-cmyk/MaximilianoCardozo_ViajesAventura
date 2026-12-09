import math
from datetime import date

def _read_required_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("El valor no puede quedar vacío.")


def _read_optional_text(prompt):
    return input(prompt).strip()


def _read_integer(prompt, minimum=1):
    while True:
        try:
            value = int(input(prompt))
            if value >= minimum:
                return value
        except ValueError:
            pass
        print(f"Ingrese un número entero mayor o igual a {minimum}.")


def _read_number(prompt, minimum=0):
    while True:
        try:
            value = float(input(prompt))
            if math.isfinite(value) and value >= minimum:
                return value
        except ValueError:
            pass
        print(f"Ingrese un número mayor o igual a {minimum}.")


def _read_date(prompt):
    while True:
        value = input(prompt).strip()
        try:
            return date.fromisoformat(value).isoformat()
        except ValueError:
            print("Ingrese una fecha válida con formato AAAA-MM-DD.")


def _read_active_state(prompt="Estado (1 activo, 0 inactivo): "):
    while True:
        value = input(prompt).strip()
        if value in ("0", "1"):
            return int(value)
        print("Ingrese 1 para activo o 0 para inactivo.")


def _validate_required_text(value):
        if not isinstance(value, str):
                raise TypeError("El valor debe ser texto.")
        value = value.strip()
        if not value:
                raise ValueError("El valor no puede quedar vacío.")
        return value

def _validate_email(value):
        email = _validate_required_text(value)
        if "@" not in email or "." not in email.rsplit("@", 1)[-1]:
                raise ValueError("Ingrese un correo electrónico válido.")
        return email