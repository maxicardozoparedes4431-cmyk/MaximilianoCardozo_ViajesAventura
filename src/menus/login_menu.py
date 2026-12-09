from pwinput import pwinput
from inputs import ask_data
from services.authentication import register_user, authenticate
from domain.validations import _validate_required_text, _validate_email
from domain.user import User
import random
import subprocess
from time import sleep

def cls():
        subprocess.run("cls", shell=True)
        sleep(random.choice([1, 1.2, 1.5, 2]))


def request_registration():
        try:
                username = ask_data("Ingrese su nombre de usuario: ", User.normalize_username)
                password = pwinput("Ingrese su contraseña: ")
                
                if password != pwinput("Repita la contraseña: "):
                        print("Las contraseñas no coinciden. Vuelva al registro.")
                        return None

                full_name = ask_data("Ingrese su nombre completo: ", _validate_required_text)
                email = ask_data("Ingrese su correo electrónico: ", _validate_email)
                phone = ask_data("Ingrese su número de teléfono: ", _validate_required_text)

                user = register_user(
                        username, password, full_name, email, phone
                )
        except (TypeError, ValueError) as error:
                input(str(error))
                return None
        input(f"Cuenta de cliente creada correctamente. ID de usuario: {user.id}")
        return user.id

def request_login():
        username = input("Usuario: ")
        password = pwinput("Contraseña: ")

        try:
                user = authenticate(username, password)
                
        except (TypeError, ValueError) as error:
                input(f"No se pudo validar el acceso. {error}")
                return None
        
        if user is None:
                input("Usuario o contraseña incorrectos.")
        else:
                input("Sesión iniciada correctamente, Presione Enter para continuar.")
                return user
