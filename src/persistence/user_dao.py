import sqlite3
import pymysql
from domain.user import User
from persistence.connection import open_connection, sql_marker

class UserDAO:

    @staticmethod
    def register_user(user, full_name, email, phone):
        connection = open_connection()
        try:
            cursor = connection.cursor()
            marker = sql_marker()
            cursor.execute(
                f"""
                INSERT INTO user (username, pass, role)
                VALUES ({marker}, {marker}, {marker})
                """,
                (user.username, user.password_hash, user.role),
            )
            user.id = cursor.lastrowid
            cursor.execute(
                f"""
                INSERT INTO client (userID, nombre, correo, telefono)
                VALUES ({marker}, {marker}, {marker}, {marker})
                """,
                (user.id, full_name, email, phone),
            )
            connection.commit()
            return user
        except (sqlite3.IntegrityError, pymysql.err.IntegrityError) as error:
            connection.rollback()
            raise ValueError(
                "El usuario, nombre o correo ya está registrado."
            ) from error
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    @staticmethod
    def show_info(row):
        return User(
            id=row[0],
            username=row[1],
            password_hash=row[2],
            role=row[3],
            client_id=row[4] if len(row) > 4 else None,
        )

    @staticmethod
    def find_by_username(username):
        connection = open_connection()
        cursor = connection.cursor()
        marker = sql_marker()
        
        sql = f"""
        SELECT u.userID, u.username, u.pass, u.role, c.id
        FROM user u
        LEFT JOIN client c ON c.userID = u.userID
        WHERE u.username = {marker}
        """

        cursor.execute(sql, (username,))
        fila = cursor.fetchone()
        connection.commit()
        connection.close()

        if fila is None:
            return None

        return UserDAO.show_info(fila)


    @staticmethod
    def list_users():
        connection = open_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT u.userID, u.username, u.pass, u.role, c.id
            FROM user u
            JOIN client c ON c.userID = u.userID
        """)
        rows = cursor.fetchall()
        connection.close()
        users = []
        for row in rows:
            users.append(UserDAO.show_info(row))

        return users

    @staticmethod
    def delete_user(user):
        connection = open_connection()
        cursor = connection.cursor()
        marker = sql_marker()

        sql = f"""
        DELETE FROM user WHERE userID = {marker}
        """
        cursor.execute(sql, (user.id,))
        connection.commit()
        connection.close()

    @staticmethod
    def update_user(user):
        connection = open_connection()
        cursor = connection.cursor()
        marker = sql_marker()

        sql = f"""
        UPDATE user
        SET username = {marker}
        WHERE userID = {marker}
        """

        cursor.execute(sql, (user.username, user.id))
        connection.commit()
        connection.close()

