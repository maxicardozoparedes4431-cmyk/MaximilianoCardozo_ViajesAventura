import bcrypt

from persistence.connection import open_connection, sql_marker


def load_data():
    connection = open_connection()
    cursor = connection.cursor()
    marker = sql_marker()

    users = [
        ("cliente1", "cliente123", "client"),
        ("cliente2", "cliente123", "client"),
        ("cliente3", "cliente123", "client"),
        ("cliente4", "cliente123", "client"),
        ("admin", "admin123", "admin"),
    ]

    clients = [
        ("cliente1", "Camila González", "camila.gonzalez@example.test", "+56 9 6123 4567"),
        ("cliente2", "Matías Rojas", "matias.rojas@example.test", "+56 9 7234 5678"),
        ("cliente3", "Valentina Muñoz", "valentina.munoz@example.test", "+56 9 8345 6789"),
        ("cliente4", "Benjamín Silva", "benjamin.silva@example.test", "+56 9 9456 7890"),
        ("admin", "Fernanda Pérez", "fernanda.perez@example.test", "+56 9 5567 8901"),
    ]

    packages = [
        ("Aventura en Torres del Paine", "2027-01-10", "2027-01-17",
        899990, 1, 12, "Recorrido por los paisajes de la Patagonia chilena."),
        ("Desierto de Atacama", "2027-03-05", "2027-03-10",
        699990, 1, 15, "Exploración del desierto y sus principales atractivos."),
        ("Descubre Rapa Nui", "2027-05-01", "2027-05-07",
        1099990, 1, 10, "Visita a los sitios culturales y naturales de Rapa Nui."),
    ]

    destinations = [
        ("Torres del Paine", "Chile",
        "Parque nacional de la Región de Magallanes.", 150000, 1),
        ("San Pedro de Atacama", "Chile",
        "Localidad del desierto de Atacama.", 120000, 1),
        ("Rapa Nui", "Chile",
        "Isla chilena conocida por sus sitios arqueológicos.", 250000, 1),
    ]

    try:
        for username, password, role in users:
            cursor.execute(
                f"SELECT userID FROM user WHERE username = {marker}",
                (username,),
            )
            if cursor.fetchone() is None:
                password_hash = bcrypt.hashpw(
                    password.encode("utf-8"), bcrypt.gensalt()
                ).decode("utf-8")
                cursor.execute(
                    f"""
                    INSERT INTO user (username, pass, role)
                    VALUES ({marker}, {marker}, {marker})
                    """,
                    (username, password_hash, role),
                )

        for username, client_name, email, phone in clients:
            cursor.execute(
                f"""
                INSERT INTO client (userID, nombre, correo, telefono)
                SELECT u.userID, {marker}, {marker}, {marker}
                FROM user u
                WHERE u.username = {marker}
                    AND NOT EXISTS (
                        SELECT 1
                        FROM client c
                        WHERE c.correo = {marker} OR c.userID = u.userID
                )
                """,
                (client_name, email, phone, username, email),
            )

        for package_data in packages:
            cursor.execute(
                f"""
                INSERT INTO package (
                    name, start_date, end_date, base_price,
                    state, max_capacity, description
                )
                SELECT {marker}, {marker}, {marker}, {marker},
                {marker}, {marker}, {marker}
                WHERE NOT EXISTS (
                    SELECT 1 FROM package WHERE name = {marker}
                )
                """,
                (*package_data, package_data[0]),
            )

        for destination_data in destinations:
            cursor.execute(
                f"""
                INSERT INTO destinations (
                    name, country, description, base_price, status
                )
                SELECT {marker}, {marker}, {marker}, {marker}, {marker}
                WHERE NOT EXISTS (
                    SELECT 1 FROM destinations
                    WHERE name = {marker} AND country = {marker}
                )
                """,
                (*destination_data, destination_data[0], destination_data[1]),
            )

        package_destinations = [
            ("Aventura en Torres del Paine", "Torres del Paine", 1, 0),
            ("Desierto de Atacama", "San Pedro de Atacama", 1, 0),
            ("Descubre Rapa Nui", "Rapa Nui", 1, 0),
        ]
        for package_name, destination_name, visit_order, additional_cost in package_destinations:
            cursor.execute(
                f"""
                INSERT INTO package_destination (
                    package_id, destination_id, visit_order,
                    additional_cost, package_destination_status
                )
                SELECT p.id, d.id, {marker}, {marker}, {marker}
                FROM package p
                JOIN destinations d ON d.name = {marker}
                WHERE p.name = {marker}
                AND NOT EXISTS (
                    SELECT 1
                    FROM package_destination pd
                    WHERE pd.package_id = p.id
                        AND pd.destination_id = d.id
                )
                """,
                (visit_order, additional_cost, "active", destination_name, package_name),
            )

        reservations = [
            ("cliente1", "Aventura en Torres del Paine", "2026-11-20", 2, 1799980, "confirmed"),
            ("cliente2", "Desierto de Atacama", "2026-11-22", 1, 699990, "pending"),
            ("cliente3", "Descubre Rapa Nui", "2026-11-25", 2, 2199980, "confirmed"),
        ]
        for username, package_name, reservation_date, people_count, total_cost, status in reservations:
            cursor.execute(
                f"""
                INSERT INTO reservations (
                    customer_id, package_id, reservation_date,
                    people_count, total_cost, status
                )
                SELECT c.id, p.id, {marker}, {marker}, {marker}, {marker}
                FROM client c
                JOIN user u ON u.userID = c.userID
                JOIN package p ON p.name = {marker}
                WHERE u.username = {marker}
                AND NOT EXISTS (
                    SELECT 1
                    FROM reservations r
                    WHERE r.customer_id = c.id
                        AND r.package_id = p.id
                        AND r.reservation_date = {marker}
                )
                """,
                (
                    reservation_date,
                    people_count,
                    total_cost,
                    status,
                    package_name,
                    username,
                    reservation_date,
                ),
            )

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()
