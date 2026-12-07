from pwinput import pwinput
from inputs import ask_data
from services.authentication import register_user, authenticate
from domain.user import User
import random
import subprocess
from time import sleep

def cls():
        subprocess.run("cls", shell=True)
        sleep(random.choice([1, 1.2, 1.5, 2]))

def request_registration():
        try:
                user_id = ask_data("ID del cliente: ", int)
                username = ask_data("Ingrese su nombre de usuario: ", User.normalize_username)
                password = pwinput("Ingrese su contraseña: ")
                
                if password != pwinput("Repita la contraseña: "):
                        print("Las contraseñas no coinciden. Vuelva al registro.")
                        return None
                        
                user_id = register_user(user_id, username, password, "client")
        except (TypeError, ValueError) as error:
                input(error)
                return None
        input(f"Cuenta creada correctamente. ID: {user_id}")
        return user_id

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
