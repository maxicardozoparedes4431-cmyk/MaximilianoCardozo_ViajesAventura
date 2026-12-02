from getpass import getpass
from inputs import ask_data
from servicios.auntenthication import register_user, authenticate
from dominio.user import User

def request_registration():
        try:
                client_id = ask_data("ID del cliente: ", int)
                username = ask_data("Ingrese su nombre de usuario: ", User.normalize_username)
                password = ask_data("Ingrese su contraseña: ", User.validate_password, getpass)
                
                if password != getpass("Repita la contraseña: "):
                        print("Las contraseñas no coinciden. Vuelva al registro.")
                        return None
                
                role = ask_data("Rol: ", User.validate_role)
                user_id = register_user(client_id, username, password, role)
        except (TypeError, ValueError) as error:
                print(error)
                return None
        input(f"Cuenta creada correctamente. ID: {user_id}")
        return user_id

def request_login():
        username = input("Usuario: ")
        password = getpass("Contraseña: ")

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
