from persistence.create_db import create_tables
from persistence.semilla_bd import load_data
from time import sleep
from menus.login_menu import request_login, register_user
from menus.menu_admin import run_admin_menu
import subprocess
import random

def cls():
    subprocess.run("cls", shell=True)
    sleep(random.choice([1, 1.2, 1.5, 2]))

try:
    create_tables()
    load_data()
except Exception as e:
    print("")

while True:

    while True: # menu de inicio de sesion
        cls()
        print("---- VIAJES AVENTURA ----")
        print("1. Iniciar Sesión")
        print("2. Registrarse")
        print("3. Salir")

        startoption = input("Seleccione una opcion: ")

        try:
            if startoption.isdigit():
                print(startoption)
        except ValueError:
            print("Ingrese un valor de 1 al 3")

        if startoption == "1":
            cls()
            account = request_login()
            if account is not None:
                break
        elif startoption == "2":
            register_user()
        elif startoption == "3":
            break
        else:
            input("Opcion invalida, por favor seleccione una opcion del 1 al 3")

    try:
        if account.role == "admin":
            run_admin_menu(account)
            account = None
        else:
            input("Bienvenido, Usuario")
            account = None

    except Exception:
        print("Saliendo...")
        break