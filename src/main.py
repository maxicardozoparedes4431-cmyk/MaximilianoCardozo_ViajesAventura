from persistence.create_db import create_tables
from persistence.seed_db import load_data
from time import sleep
from menus.login_menu import request_login, request_registration
from menus.menu_admin import run_admin_menu
from menus.menu_client import run_client_menu
import subprocess
import random
from domain.validations import _read_integer

def cls():
    subprocess.run("cls", shell=True)
    sleep(random.choice([1, 1.2, 1.5, 2]))

try:
    create_tables()
    load_data()
except Exception as e:
    print(f"No se pudo inicializar la base de datos: {e}")
    raise SystemExit(1)

while True:
    account = None

    while True: # menu de inicio de sesion
        cls()
        print("---- VIAJES AVENTURA ----")
        print("1. Iniciar Sesión")
        print("2. Registrarse")
        print("3. Salir")

        startoption = _read_integer("Seleccione una opción: ", minimum=1)


        if startoption == 1:
            cls()
            account = request_login()
            if account is not None:
                break
        elif startoption == 2:
            cls()
            request_registration()
        elif startoption == 3:
            break
        else:
            input("Opcion invalida, por favor seleccione una opcion del 1 al 3")

    if startoption == 3:
        break

    try:
        if account is not None:
            if account.role == "admin":
                run_admin_menu(account)
            else:
                run_client_menu(account)
    except Exception as error:
        print(f"Ocurrió un error durante la ejecución del menú: {error}")