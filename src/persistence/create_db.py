from persistence.connection import (open_connection, get_engine)


def create_tables():
    connection = open_connection()
    cursor = connection.cursor()
    if get_engine() == "sqlite":
        sql_client = '''
        CREATE TABLE IF NOT EXISTS client (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            userID INTEGER NOT NULL UNIQUE,
            nombre TEXT NOT NULL UNIQUE,
            correo TEXT NOT NULL UNIQUE,
            telefono TEXT,
            CONSTRAINT fk_client_user FOREIGN KEY (userID) 
            REFERENCES user(userID)
        );
        '''
                
        sql_package = '''
        CREATE TABLE IF NOT EXISTS package (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            start_date DATE,
            end_date DATE,
            base_price REAL,
            state INTEGER DEFAULT 1,
            max_capacity INTEGER NOT NULL,
            description TEXT
        );
        '''

        sql_destination = '''
        CREATE TABLE IF NOT EXISTS destinations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            country TEXT NOT NULL,
            description TEXT,
            base_price REAL,
            status INTEGER DEFAULT 1
        );
        '''

        sql_package_destination = '''
        CREATE TABLE IF NOT EXISTS package_destination (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            package_id INTEGER NOT NULL,
            destination_id INTEGER NOT NULL,
            visit_order INTEGER,
            additional_cost REAL DEFAULT 0,
            package_destination_status TEXT,
            CONSTRAINT fk_pkg_dest_package
            FOREIGN KEY (package_id) REFERENCES package(id),
            CONSTRAINT fk_pkg_dest_destination
            FOREIGN KEY (destination_id) REFERENCES destinations(id)
        );
        '''

        sql_reservation = '''
        CREATE TABLE IF NOT EXISTS reservations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            package_id INTEGER NOT NULL,
            reservation_date DATE,
            people_count INTEGER NOT NULL,
            total_cost REAL NOT NULL,
            status TEXT DEFAULT 'pending',
            CONSTRAINT fk_reservations_customer
            FOREIGN KEY (customer_id) REFERENCES client(id),
            CONSTRAINT fk_reservations_package
            FOREIGN KEY (package_id) REFERENCES package(id)
        );
        '''

        sql_user = '''
        CREATE TABLE IF NOT EXISTS user (
            userID INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            pass TEXT NOT NULL,
            role TEXT DEFAULT 'client'
        );
        '''
    else:   
        sql_client = '''
        CREATE TABLE IF NOT EXISTS client (
            id INT AUTO_INCREMENT PRIMARY KEY,
            userID INT NOT NULL UNIQUE,
            nombre VARCHAR(150) NOT NULL UNIQUE,
            correo VARCHAR(150) NOT NULL UNIQUE,
            telefono VARCHAR(20),
            CONSTRAINT fk_client_user FOREIGN KEY (userID) 
            REFERENCES user(userID)
        );
        '''
        
        sql_package = '''
        CREATE TABLE IF NOT EXISTS package (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(150) NOT NULL,
            start_date DATE,
            end_date DATE,
            base_price DECIMAL(10, 2),
            state BOOLEAN DEFAULT TRUE,
            max_capacity INT NOT NULL,
            description TEXT
        );
        '''

        sql_destination = '''
        CREATE TABLE IF NOT EXISTS destinations (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(150) NOT NULL,
            country VARCHAR(100) NOT NULL,
            description TEXT,
            base_price DECIMAL(10, 2),
            status BOOLEAN DEFAULT TRUE
        );
        '''

        sql_package_destination = '''
        CREATE TABLE IF NOT EXISTS package_destination (
            id INT AUTO_INCREMENT PRIMARY KEY,
            package_id INT NOT NULL,
            destination_id INT NOT NULL,
            visit_order INT,
            additional_cost DECIMAL(10, 2) DEFAULT 0,
            package_destination_status VARCHAR(50),
            CONSTRAINT fk_pkg_dest_package
            FOREIGN KEY (package_id) REFERENCES package(id),
            CONSTRAINT fk_pkg_dest_destination
            FOREIGN KEY (destination_id) REFERENCES destinations(id)
        );
        '''

        sql_reservation = '''
        CREATE TABLE IF NOT EXISTS reservations (
            id INT AUTO_INCREMENT PRIMARY KEY,
            customer_id INT NOT NULL,
            package_id INT NOT NULL,
            reservation_date DATE,
            people_count INT NOT NULL,
            total_cost DECIMAL(10, 2) NOT NULL,
            status VARCHAR(50) DEFAULT 'pending',
            CONSTRAINT fk_reservations_customer
            FOREIGN KEY (customer_id) REFERENCES client(id),
            CONSTRAINT fk_reservations_package
            FOREIGN KEY (package_id) REFERENCES package(id)
        );
        '''

        sql_user = '''
        CREATE TABLE IF NOT EXISTS user (
            userID INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(40) NOT NULL UNIQUE,
            pass VARCHAR(255) NOT NULL,
            role VARCHAR(50) DEFAULT 'client'
        );
        '''

    cursor.execute(sql_user)
    cursor.execute(sql_client)
    cursor.execute(sql_package)
    cursor.execute(sql_destination)
    cursor.execute(sql_package_destination)
    cursor.execute(sql_reservation)


    connection.commit()
    connection.close()
