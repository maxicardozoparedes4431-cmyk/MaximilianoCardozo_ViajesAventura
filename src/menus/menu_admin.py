import math
from datetime import date
from getpass import getpass

from dominio.user import User
from persistence.admin_dao import AdminDAO
from servicios.auntenthication import create_hash
import subprocess
import random
from time import sleep

def cls():
    subprocess.run("cls", shell=True)
    sleep(random.choice([1, 1.2, 1.5, 2]))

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


def _read_reservation_status():
    valid_statuses = ("pending", "confirmed", "cancelled")
    while True:
        value = input(
            "Estado (pending, confirmed o cancelled): "
        ).strip().lower()
        if value in valid_statuses:
            return value
        print("Seleccione pending, confirmed o cancelled.")


def _read_email():
    while True:
        email = _read_required_text("Correo electrónico: ")
        if "@" in email and "." in email.rsplit("@", 1)[-1]:
            return email
        print("Ingrese un correo electrónico válido.")


def _read_date_range():
    start_date = _read_date("Fecha de inicio (AAAA-MM-DD): ")
    end_date = _read_date("Fecha de término (AAAA-MM-DD): ")
    if end_date <= start_date:
        raise ValueError("La fecha de término debe ser posterior al inicio.")
    return start_date, end_date


def _display_table(title, headers, rows):
    print(f"\n--- {title} ---")
    if not rows:
        print("No hay registros.")
        return
    print(" | ".join(headers))
    for row in rows:
        print(" | ".join("-" if value is None else str(value) for value in row))


def _prompt_existing_id(prompt, rows, id_index=0):
    if not rows:
        raise ValueError("No hay registros disponibles.")
    selected_id = _read_integer(prompt)
    if not any(row[id_index] == selected_id for row in rows):
        raise ValueError(f"No existe un registro con ID {selected_id}.")
    return selected_id


def _confirm_delete():
    return input("¿Confirma la eliminación? (s/N): ").strip().lower() == "s"


def _run_crud_menu(title, list_action, create_action, update_action, delete_action):
    actions = {
        "1": create_action,
        "2": list_action,
        "3": update_action,
        "4": delete_action,
    }

    while True:
        cls()
        print(f"\n--- {title.upper()} ---")
        print("1. Crear")
        print("2. Listar")
        print("3. Actualizar")
        print("4. Eliminar")
        print("0. Volver")
        choice = input("Seleccione una opción: ").strip()

        if choice == "0":
            return
        action = actions.get(choice)
        if action is None:
            print("Opción inválida.")
            continue

        try:
            action()
        except Exception as error:
            print(f"No se pudo completar la operación: {error}")
        input("Presione Enter para continuar...")


def _list_clients():
    cls()
    rows = AdminDAO.list_clients()
    _display_table(
        "Clientes",
        ("ID", "ID usuario", "Nombre", "Correo", "Teléfono"),
        rows,
    )


def _create_client():
    cls()
    username = User.normalize_username(
        _read_required_text("Nombre de usuario: ")
    )
    password = User.validate_password(getpass("Contraseña: "))
    if password != getpass("Repita la contraseña: "):
        raise ValueError("Las contraseñas no coinciden.")
    full_name = _read_required_text("Nombre completo: ")
    email = _read_email()
    phone = _read_optional_text("Teléfono: ")
    AdminDAO.create_client(
        username, create_hash(password), full_name, email, phone
    )
    print("Cliente creado correctamente.")


def _update_client():
    cls()
    clients = AdminDAO.list_clients()
    _display_table(
        "Clientes",
        ("ID", "ID usuario", "Nombre", "Correo", "Teléfono"),
        clients,
    )
    client_id = _prompt_existing_id("ID del cliente: ", clients)
    full_name = _read_required_text("Nombre completo: ")
    email = _read_email()
    phone = _read_optional_text("Teléfono: ")
    AdminDAO.update_client(client_id, full_name, email, phone)
    print("Cliente actualizado correctamente.")


def _delete_client():
    cls()
    clients = AdminDAO.list_clients()
    _display_table(
        "Clientes",
        ("ID", "ID usuario", "Nombre", "Correo", "Teléfono"),
        clients,
    )
    client_id = _prompt_existing_id("ID del cliente: ", clients)
    if _confirm_delete():
        AdminDAO.delete_client(client_id)
        print("Cliente eliminado correctamente.")


def _list_packages():
    cls()
    rows = AdminDAO.list_packages()
    _display_table(
        "Paquetes",
        ("ID", "Nombre", "Inicio", "Término", "Precio", "Activo",
        "Capacidad", "Descripción"),
        rows,
    )


def _read_package_fields():
    cls()
    name = _read_required_text("Nombre del paquete: ")
    start_date, end_date = _read_date_range()
    base_price = _read_number("Precio base: ")
    state = _read_active_state()
    max_capacity = _read_integer("Capacidad máxima: ")
    description = _read_optional_text("Descripción: ")
    return (name, start_date, end_date, base_price, state,
            max_capacity, description)


def _create_package():
    cls()
    AdminDAO.create_package(*_read_package_fields())
    print("Paquete creado correctamente.")


def _update_package():
    cls()
    packages = AdminDAO.list_packages()
    _display_table(
        "Paquetes",
        ("ID", "Nombre", "Inicio", "Término", "Precio", "Activo",
        "Capacidad", "Descripción"),
        packages,
    )
    package_id = _prompt_existing_id("ID del paquete: ", packages)
    AdminDAO.update_package(package_id, *_read_package_fields())
    print("Paquete actualizado correctamente.")


def _delete_package():
    cls()
    packages = AdminDAO.list_packages()
    _display_table(
        "Paquetes",
        ("ID", "Nombre", "Inicio", "Término", "Precio", "Activo",
        "Capacidad", "Descripción"),
        packages,
    )
    package_id = _prompt_existing_id("ID del paquete: ", packages)
    if _confirm_delete():
        AdminDAO.delete_package(package_id)
        print("Paquete eliminado correctamente.")


def _list_destinations():
    cls()
    rows = AdminDAO.list_destinations()
    _display_table(
        "Destinos",
        ("ID", "Nombre", "País", "Descripción", "Precio base", "Activo"),
        rows,
    )


def _read_destination_fields():
    cls()
    name = _read_required_text("Nombre del destino: ")
    country = _read_required_text("País: ")
    description = _read_optional_text("Descripción: ")
    base_price = _read_number("Precio base: ")
    status = _read_active_state()
    return name, country, description, base_price, status


def _create_destination():
    cls()
    AdminDAO.create_destination(*_read_destination_fields())
    print("Destino creado correctamente.")


def _update_destination():
    cls()
    destinations = AdminDAO.list_destinations()
    _display_table(
        "Destinos",
        ("ID", "Nombre", "País", "Descripción", "Precio base", "Activo"),
        destinations,
    )
    destination_id = _prompt_existing_id("ID del destino: ", destinations)
    AdminDAO.update_destination(
        destination_id, *_read_destination_fields()
    )
    print("Destino actualizado correctamente.")


def _delete_destination():
    cls()
    destinations = AdminDAO.list_destinations()
    _display_table(
        "Destinos",
        ("ID", "Nombre", "País", "Descripción", "Precio base", "Activo"),
        destinations,
    )
    destination_id = _prompt_existing_id("ID del destino: ", destinations)
    if _confirm_delete():
        AdminDAO.delete_destination(destination_id)
        print("Destino eliminado correctamente.")


def _list_package_destinations():
    cls()
    rows = AdminDAO.list_package_destinations()
    _display_table(
        "Destinos asociados a paquetes",
        ("ID relación", "ID paquete", "Paquete", "ID destino", "Destino",
        "Orden", "Costo adicional", "Estado"),
        rows,
    )


def _read_package_destination_fields():
    cls()
    packages = AdminDAO.list_packages()
    destinations = AdminDAO.list_destinations()
    _display_table("Paquetes", ("ID", "Nombre"), [(row[0], row[1]) for row in packages])
    _display_table(
        "Destinos",
        ("ID", "Nombre"),
        [(row[0], row[1]) for row in destinations],
    )
    package_id = _prompt_existing_id("ID del paquete: ", packages)
    destination_id = _prompt_existing_id("ID del destino: ", destinations)
    visit_order = _read_integer("Orden de visita: ")
    additional_cost = _read_number("Costo adicional: ")
    status = input("Estado de la relación: ").strip() or "active"
    return package_id, destination_id, visit_order, additional_cost, status


def _create_package_destination():
    cls()
    AdminDAO.create_package_destination(
        *_read_package_destination_fields()
    )
    print("Destino asociado al paquete correctamente.")


def _update_package_destination():
    links = AdminDAO.list_package_destinations()
    _list_package_destinations()
    link_id = _prompt_existing_id("ID de la relación: ", links)
    AdminDAO.update_package_destination(
        link_id, *_read_package_destination_fields()
    )
    print("Relación actualizada correctamente.")


def _delete_package_destination():
    cls()
    links = AdminDAO.list_package_destinations()
    _list_package_destinations()
    link_id = _prompt_existing_id("ID de la relación: ", links)
    if _confirm_delete():
        AdminDAO.delete_package_destination(link_id)
        print("Relación eliminada correctamente.")


def _list_reservations():
    cls()
    rows = AdminDAO.list_reservations()
    _display_table(
        "Reservas",
        ("ID", "ID cliente", "Cliente", "ID paquete", "Paquete", "Fecha",
        "Personas", "Costo total", "Estado"),
        rows,
    )


def _read_reservation_fields():
    cls()
    clients = AdminDAO.list_clients()
    packages = AdminDAO.list_packages()
    _display_table(
        "Clientes",
        ("ID", "Nombre"),
        [(row[0], row[2]) for row in clients],
    )
    _display_table(
        "Paquetes",
        ("ID", "Nombre"),
        [(row[0], row[1]) for row in packages],
    )
    customer_id = _prompt_existing_id("ID del cliente: ", clients)
    package_id = _prompt_existing_id("ID del paquete: ", packages)
    reservation_date = _read_date("Fecha de reserva (AAAA-MM-DD): ")
    people_count = _read_integer("Cantidad de personas: ")
    total_cost = _read_number("Costo total: ")
    status = _read_reservation_status()
    return (customer_id, package_id, reservation_date, people_count,
            total_cost, status)


def _create_reservation():
    cls()
    AdminDAO.create_reservation(*_read_reservation_fields())
    print("Reserva creada correctamente.")


def _update_reservation():
    cls()
    reservations = AdminDAO.list_reservations()
    _list_reservations()
    reservation_id = _prompt_existing_id("ID de la reserva: ", reservations)
    AdminDAO.update_reservation(
        reservation_id, *_read_reservation_fields()
    )
    print("Reserva actualizada correctamente.")


def _delete_reservation():
    cls()
    reservations = AdminDAO.list_reservations()
    _list_reservations()
    reservation_id = _prompt_existing_id("ID de la reserva: ", reservations)
    if _confirm_delete():
        AdminDAO.delete_reservation(reservation_id)
        print("Reserva eliminada correctamente.")


def run_admin_menu(account):
    menus = {
        "1": (
            "Clientes",
            _list_clients,
            _create_client,
            _update_client,
            _delete_client,
        ),
        "2": (
            "Paquetes",
            _list_packages,
            _create_package,
            _update_package,
            _delete_package,
        ),
        "3": (
            "Destinos",
            _list_destinations,
            _create_destination,
            _update_destination,
            _delete_destination,
        ),
        "4": (
            "Reservas",
            _list_reservations,
            _create_reservation,
            _update_reservation,
            _delete_reservation,
        ),
        "5": (
            "Relaciones paquete-destino",
            _list_package_destinations,
            _create_package_destination,
            _update_package_destination,
            _delete_package_destination,
        ),
    }

    while True:
        cls()
        print(f"\n--- ADMINISTRACIÓN ({account.username}) ---")
        print("1. Clientes")
        print("2. Paquetes")
        print("3. Destinos")
        print("4. Reservas")
        print("5. Destinos de paquetes")
        print("0. Cerrar sesión")
        choice = input("Seleccione una opción: ").strip()

        if choice == "0":
            return
        selected_menu = menus.get(choice)
        if selected_menu is None:
            print("Opción inválida.")
            continue
        _run_crud_menu(*selected_menu)
