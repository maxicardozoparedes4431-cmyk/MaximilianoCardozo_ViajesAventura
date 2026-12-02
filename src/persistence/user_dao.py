from dominio.user import User
from persistence.connection import open_connection, sql_marker

class UserDAO:

    @staticmethod
    def register_user(user):
        connection = open_connection()
        cursor = connection.cursor()
        marker = sql_marker()
        sql = f"""
        INSERT INTO usuario (nombre, pass, client_id, role)
        VALUES ({marker}, {marker}, {marker}, {marker})
        """
        cursor.execute(sql, (user.username, user.pass_hash, user.client_id, user.role))
        user.id = cursor.lastrowid
        connection.commit()
        connection.close()
        return user

    @staticmethod
    def show_info(row):
        return User(
            id=row[0],
            username=row[1],
            password_hash=row[2],
            client_id=row[3],
            role=row[4]
        )

    @staticmethod
    def find_by_username(username):
        connection = open_connection()
        cursor = connection.cursor()
        marker = sql_marker()
        
        sql = f"""
        SELECT u.userID, u.username, u.pass, c.id, u.role
        FROM user u
        JOIN client c ON c.userID = u.userID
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
            SELECT u.userID, u.username, u.pass, c.id, u.role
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

