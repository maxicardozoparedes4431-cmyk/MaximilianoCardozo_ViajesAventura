from persistence.connection import open_connection, sql_marker


class AdminDAO:
    @staticmethod
    def _fetch_all(sql, parameters=()):
        connection = open_connection()
        try:
            cursor = connection.cursor()
            cursor.execute(sql, parameters)
            return cursor.fetchall()
        finally:
            connection.close()

    @staticmethod
    def _fetch_one(sql, parameters=()):
        connection = open_connection()
        try:
            cursor = connection.cursor()
            cursor.execute(sql, parameters)
            return cursor.fetchone()
        finally:
            connection.close()

    @staticmethod
    def _execute(sql, parameters=()):
        connection = open_connection()
        try:
            cursor = connection.cursor()
            cursor.execute(sql, parameters)
            connection.commit()
            return cursor.lastrowid
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    @staticmethod
    def list_clients():
        return AdminDAO._fetch_all("""
            SELECT id, userID, nombre, correo, telefono
            FROM client
            ORDER BY id
        """)

    @staticmethod
    @staticmethod
    def create_client(username, password_hash, full_name, email, phone):
        marker = sql_marker()
        connection = open_connection()
        try:
            cursor = connection.cursor()
            cursor.execute(
                f"""
                INSERT INTO user (username, pass, role)
                VALUES ({marker}, {marker}, 'client')
                """,
                (username, password_hash),
            )
            user_id = cursor.lastrowid
            cursor.execute(
                f"""
                INSERT INTO client (userID, nombre, correo, telefono)
                VALUES ({marker}, {marker}, {marker}, {marker})
                """,
                (user_id, full_name, email, phone),
            )
            client_id = cursor.lastrowid
            connection.commit()
            return client_id
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    @staticmethod
    def update_client(client_id, full_name, email, phone):
        marker = sql_marker()
        AdminDAO._execute(
            f"""
            UPDATE client
            SET nombre = {marker}, correo = {marker}, telefono = {marker}
            WHERE id = {marker}
            """,
            (full_name, email, phone, client_id),
        )

    @staticmethod
    def delete_client(client_id):
        marker = sql_marker()
        connection = open_connection()
        try:
            cursor = connection.cursor()
            cursor.execute(
                f"SELECT userID FROM client WHERE id = {marker}",
                (client_id,),
            )
            row = cursor.fetchone()
            if row is None:
                raise ValueError(f"No existe un cliente con ID {client_id}.")
            cursor.execute(
                f"DELETE FROM client WHERE id = {marker}",
                (client_id,),
            )
            cursor.execute(
                f"DELETE FROM user WHERE userID = {marker}",
                (row[0],),
            )
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    @staticmethod
    def list_packages():
        return AdminDAO._fetch_all("""
            SELECT id, name, start_date, end_date, base_price,
                   state, max_capacity, description
            FROM package
            ORDER BY id
        """)

    @staticmethod
    def create_package(name, start_date, end_date, base_price, state,
                       max_capacity, description):
        marker = sql_marker()
        return AdminDAO._execute(
            f"""
            INSERT INTO package (
                name, start_date, end_date, base_price,
                state, max_capacity, description
            )
            VALUES ({marker}, {marker}, {marker}, {marker},
                    {marker}, {marker}, {marker})
            """,
            (name, start_date, end_date, base_price, state,
             max_capacity, description),
        )

    @staticmethod
    def update_package(package_id, name, start_date, end_date, base_price,
                       state, max_capacity, description):
        marker = sql_marker()
        AdminDAO._execute(
            f"""
            UPDATE package
            SET name = {marker}, start_date = {marker}, end_date = {marker},
                base_price = {marker}, state = {marker},
                max_capacity = {marker}, description = {marker}
            WHERE id = {marker}
            """,
            (name, start_date, end_date, base_price, state,
             max_capacity, description, package_id),
        )

    @staticmethod
    def delete_package(package_id):
        marker = sql_marker()
        AdminDAO._execute(
            f"DELETE FROM package WHERE id = {marker}",
            (package_id,),
        )

    @staticmethod
    def list_destinations():
        return AdminDAO._fetch_all("""
            SELECT id, name, country, description, base_price, status
            FROM destinations
            ORDER BY id
        """)

    @staticmethod
    def create_destination(name, country, description, base_price, status):
        marker = sql_marker()
        return AdminDAO._execute(
            f"""
            INSERT INTO destinations (
                name, country, description, base_price, status
            )
            VALUES ({marker}, {marker}, {marker}, {marker}, {marker})
            """,
            (name, country, description, base_price, status),
        )

    @staticmethod
    def update_destination(destination_id, name, country, description,
                           base_price, status):
        marker = sql_marker()
        AdminDAO._execute(
            f"""
            UPDATE destinations
            SET name = {marker}, country = {marker}, description = {marker},
                base_price = {marker}, status = {marker}
            WHERE id = {marker}
            """,
            (name, country, description, base_price, status, destination_id),
        )

    @staticmethod
    def delete_destination(destination_id):
        marker = sql_marker()
        AdminDAO._execute(
            f"DELETE FROM destinations WHERE id = {marker}",
            (destination_id,),
        )

    @staticmethod
    def list_package_destinations():
        return AdminDAO._fetch_all("""
            SELECT pd.id, pd.package_id, p.name, pd.destination_id, d.name,
                   pd.visit_order, pd.additional_cost,
                   pd.package_destination_status
            FROM package_destination pd
            JOIN package p ON p.id = pd.package_id
            JOIN destinations d ON d.id = pd.destination_id
            ORDER BY pd.package_id, pd.visit_order, pd.id
        """)

    @staticmethod
    def create_package_destination(package_id, destination_id, visit_order,
                                   additional_cost, status):
        marker = sql_marker()
        return AdminDAO._execute(
            f"""
            INSERT INTO package_destination (
                package_id, destination_id, visit_order,
                additional_cost, package_destination_status
            )
            VALUES ({marker}, {marker}, {marker}, {marker}, {marker})
            """,
            (package_id, destination_id, visit_order, additional_cost, status),
        )

    @staticmethod
    def update_package_destination(link_id, package_id, destination_id,
                                   visit_order, additional_cost, status):
        marker = sql_marker()
        AdminDAO._execute(
            f"""
            UPDATE package_destination
            SET package_id = {marker}, destination_id = {marker},
                visit_order = {marker}, additional_cost = {marker},
                package_destination_status = {marker}
            WHERE id = {marker}
            """,
            (package_id, destination_id, visit_order, additional_cost,
             status, link_id),
        )

    @staticmethod
    def delete_package_destination(link_id):
        marker = sql_marker()
        AdminDAO._execute(
            f"DELETE FROM package_destination WHERE id = {marker}",
            (link_id,),
        )

    @staticmethod
    def list_reservations():
        return AdminDAO._fetch_all("""
            SELECT r.id, r.customer_id, c.nombre, r.package_id, p.name,
                   r.reservation_date, r.people_count, r.total_cost, r.status
            FROM reservations r
            JOIN client c ON c.id = r.customer_id
            JOIN package p ON p.id = r.package_id
            ORDER BY r.id
        """)

    @staticmethod
    def create_reservation(customer_id, package_id, reservation_date,
                           people_count, total_cost, status):
        marker = sql_marker()
        return AdminDAO._execute(
            f"""
            INSERT INTO reservations (
                customer_id, package_id, reservation_date,
                people_count, total_cost, status
            )
            VALUES ({marker}, {marker}, {marker}, {marker}, {marker}, {marker})
            """,
            (customer_id, package_id, reservation_date, people_count,
             total_cost, status),
        )

    @staticmethod
    def update_reservation(reservation_id, customer_id, package_id,
                           reservation_date, people_count, total_cost, status):
        marker = sql_marker()
        AdminDAO._execute(
            f"""
            UPDATE reservations
            SET customer_id = {marker}, package_id = {marker},
                reservation_date = {marker}, people_count = {marker},
                total_cost = {marker}, status = {marker}
            WHERE id = {marker}
            """,
            (customer_id, package_id, reservation_date, people_count,
             total_cost, status, reservation_id),
        )

    @staticmethod
    def delete_reservation(reservation_id):
        marker = sql_marker()
        AdminDAO._execute(
            f"DELETE FROM reservations WHERE id = {marker}",
            (reservation_id,),
        )
