from datetime import date

from persistence.connection import open_connection, sql_marker

class ClientDAO:
    @staticmethod
    def list_available_packages():
        connection = open_connection()
        try:
            cursor = connection.cursor()
            cursor.execute("""
                SELECT p.id, p.name, p.start_date, p.end_date,
                    p.base_price + COALESCE((
                        SELECT SUM(pd.additional_cost)
                        FROM package_destination pd
                        JOIN destinations d ON d.id = pd.destination_id
                        WHERE pd.package_id = p.id
                            AND pd.package_destination_status = 'active'
                            AND d.status = 1
                    ), 0) AS price_per_person,
                    p.max_capacity - COALESCE((
                        SELECT SUM(r.people_count)
                        FROM reservations r
                        WHERE r.package_id = p.id
                            AND r.status IN ('pending', 'confirmed')
                    ), 0) AS available_spots,
                    p.description
                FROM package p
                WHERE p.state = 1
                    AND p.start_date >= CURRENT_DATE
                ORDER BY p.start_date, p.id
            """)
            packages = cursor.fetchall()
            if not packages:
                return []

            cursor.execute("""
                SELECT pd.package_id, d.name, d.country, d.description
                FROM package_destination pd
                JOIN destinations d ON d.id = pd.destination_id
                WHERE pd.package_destination_status = 'active'
                    AND d.status = 1
                ORDER BY pd.package_id, pd.visit_order, d.id
            """)
            destinations_by_package = {}
            for package_id, name, country, description in cursor.fetchall():
                destinations_by_package.setdefault(package_id, []).append(
                    (name, country, description)
                )

            return [
                (
                    package_id,
                    name,
                    start_date,
                    end_date,
                    price,
                    available_spots,
                    description,
                    tuple(destinations_by_package.get(package_id, ())),
                )
                for (
                    package_id,
                    name,
                    start_date,
                    end_date,
                    price,
                    available_spots,
                    description,
                ) in packages
            ]
        finally:
            connection.close()

    @staticmethod
    def create_reservation(customer_id, package_id, people_count):
        marker = sql_marker()
        connection = open_connection()
        try:
            cursor = connection.cursor()
            cursor.execute(
                f"""
                SELECT p.base_price + COALESCE((
                    SELECT SUM(pd.additional_cost)
                    FROM package_destination pd
                    JOIN destinations d ON d.id = pd.destination_id
                    WHERE pd.package_id = p.id
                        AND pd.package_destination_status = 'active'
                        AND d.status = 1
                ), 0),
                p.max_capacity - COALESCE((
                    SELECT SUM(r.people_count)
                    FROM reservations r
                    WHERE r.package_id = p.id
                        AND r.status IN ('pending', 'confirmed')
                ), 0)
                FROM package p
                WHERE p.id = {marker}
                    AND p.state = 1
                    AND p.start_date >= CURRENT_DATE
                """,
                (package_id,),
            )
            package = cursor.fetchone()
            if package is None:
                raise ValueError("El paquete no existe o no está disponible.")

            price_per_person, available_spots = package
            if people_count < 1:
                raise ValueError("La cantidad de personas debe ser positiva.")
            if people_count > available_spots:
                raise ValueError(
                    f"Solo quedan {max(available_spots, 0)} cupos disponibles."
                )

            total_cost = price_per_person * people_count
            cursor.execute(
                f"""
                INSERT INTO reservations (
                    customer_id, package_id, reservation_date,
                    people_count, total_cost, status
                )
                VALUES ({marker}, {marker}, {marker}, {marker}, {marker}, 'pending')
                """,
                (
                    customer_id,
                    package_id,
                    date.today().isoformat(),
                    people_count,
                    total_cost,
                ),
            )
            reservation_id = cursor.lastrowid
            connection.commit()
            return reservation_id, total_cost
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    @staticmethod
    def list_customer_reservations(customer_id):
        marker = sql_marker()
        connection = open_connection()
        try:
            cursor = connection.cursor()
            cursor.execute(
                f"""
                SELECT r.id, p.name, p.start_date, p.end_date,
                    r.reservation_date, r.people_count, r.total_cost,
                    r.status
                FROM reservations r
                JOIN package p ON p.id = r.package_id
                WHERE r.customer_id = {marker}
                ORDER BY r.reservation_date DESC, r.id DESC
                """,
                (customer_id,),
            )
            return cursor.fetchall()
        finally:
            connection.close()
