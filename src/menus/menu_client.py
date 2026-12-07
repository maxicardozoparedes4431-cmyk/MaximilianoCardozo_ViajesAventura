import subprocess

from domain.validations import _read_integer
from persistence.client_dao import ClientDAO
from time import sleep
import random

def cls():
    subprocess.run("cls", shell=True)
    sleep(random.choice([1, 1.2, 1.5, 2]))


def _display_packages(packages):
    print("\n--- PAQUETES DISPONIBLES ---")
    if not packages:
        print("No hay paquetes disponibles.")
        return

    for package in packages:
        (
            package_id,
            name,
            start_date,
            end_date,
            price,
            available_spots,
            description,
            destinations,
        ) = package
        destination_details = "; ".join(
            f"{destination_name} ({country}): "
            f"{destination_description or 'Sin descripción'}"
            for destination_name, country, destination_description in destinations
        ) or "Sin destinos asociados"
        print(
            f"\nID: {package_id}\n"
            f"Paquete: {name}\n"
            f"Destino(s): {destination_details}\n"
            f"Descripción: {description or 'Sin descripción'}\n"
            f"Fechas: {start_date} al {end_date}\n"
            f"Precio por persona: ${price:,.0f}\n"
            f"Cupos disponibles: {max(available_spots, 0)}"
        )


def _list_packages():
    cls()
    packages = ClientDAO.list_available_packages()
    _display_packages(packages)
    input("\nPresione Enter para continuar...")


def _book_package(customer_id):
    cls()
    packages = ClientDAO.list_available_packages()
    reservable_packages = [package for package in packages if package[5] > 0]
    _display_packages(packages)
    if not reservable_packages:
        input(
            "\nNo hay cupos disponibles para reservar. "
            "Presione Enter para continuar..."
        )
        return

    package_id = _read_integer("\nIngrese el ID del paquete que desea reservar: ")
    package = next(
        (item for item in reservable_packages if item[0] == package_id),
        None,
    )
    if package is None:
        print("Seleccione un paquete con cupos disponibles.")
        input("Presione Enter para continuar...")
        return

    available_spots = package[5]
    while True:
        people_count = _read_integer(
            f"Cantidad de personas (máximo {available_spots}): "
        )
        if people_count <= available_spots:
            break
        print(
            f"La cantidad no puede superar los "
            f"{available_spots} cupos disponibles."
        )

    reservation_id, total_cost = ClientDAO.create_reservation(
        customer_id=customer_id,
        package_id=package_id,
        people_count=people_count,
    )
    print(
        f"Reserva #{reservation_id} creada correctamente. "
        f"Costo total: ${total_cost:,.0f}. Estado: pendiente."
    )
    input("Presione Enter para continuar...")


def _list_reservation_history(customer_id):
    cls()
    reservations = ClientDAO.list_customer_reservations(customer_id)
    print("\n--- HISTORIAL DE RESERVAS ---")
    if not reservations:
        print("Aún no tienes reservas.")
    else:
        for reservation in reservations:
            (
                reservation_id,
                package_name,
                start_date,
                end_date,
                reservation_date,
                people_count,
                total_cost,
                status,
            ) = reservation
            print(
                f"\nReserva #{reservation_id}\n"
                f"Paquete: {package_name}\n"
                f"Fechas del viaje: {start_date} al {end_date}\n"
                f"Fecha de reserva: {reservation_date}\n"
                f"Personas: {people_count}\n"
                f"Costo total: ${total_cost:,.0f}\n"
                f"Estado: {status}"
            )
    input("\nPresione Enter para continuar...")


def run_client_menu(account):
    cls()
    actions = {
        "1": lambda: _list_packages(),
        "2": lambda: _book_package(account.client_id),
        "3": lambda: _list_reservation_history(account.client_id),
    }

    while True:
        cls()
        print(f"\n--- VIAJES AVENTURA | MENÚ | ({account.username}) ---")
        print("1. Ver paquetes y disponibilidad")
        print("2. Reservar un paquete")
        print("3. Historial de reservas")
        print("0. Cerrar sesión")
        choice = input("Seleccione una opción: ").strip()

        if choice == "0":
            return
        action = actions.get(choice)
        if action is None:
            print("Opción inválida.")
            input("Presione Enter para continuar...")
            continue
        action()
