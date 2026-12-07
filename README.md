# Viajes Aventura // Maximiliano Cardozo

# Analisís del caso
La empresa Viajes Aventura nos encargo a crear un programa de reservas de viajes con su menú de inicio de sesion y registro, en este programa, los clientes pueden realizar reservas de viajes, consultar paquetes, destinos y su disponibilidad, los clientes también pueden revisar su historial de reservas con todos los detalles necesarios.

Los administradores pueden realizar todo tipo de cambios a clientes, reservas, paquetes y destinos en base a un CRUD operando dentro de una base de datos local.

Este proyecto se realizó en base a la arquitectura de capas, los diagramas del programa, requerimientos funcionales y no funcionales se encuentran en Docs/


# Como levantar el proyecto en otro equipo

En el nuevo equipo necesitás tener instalados Git y Python 3. Luego, abre
Git Bash desde la carpeta del proyecto y ejecutá:

```git bash
git clone https://github.com/maxicardozoparedes4431-cmyk/MaximilianoCardozo_ViajesAventura
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
cp .env.example .env
```


# Iniciar con SQLite

SQLite no requiere instalar ni ejecutar un servidor de base de datos. Edita el
archivo `.env` con esta configuración:

```env
DB_ENGINE=sqlite
DB_NAME=ecotech_local.db
```

Con el entorno virtual activado, iniciá el programa desde la raíz del proyecto:

```git bash
python src\main.py
```

Las tablas y los datos de prueba se generan automáticamente en el archivo
indicado por `DB_NAME`.

# Iniciar con MySQL

Para usar MySQL, asegurate de tener instalado el servidor MySQL y de que esté
iniciado. Creá la base de datos antes de ejecutar la aplicación:

```sql
CREATE DATABASE viajesaventuradb CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Luego, configurá `.env` con los datos de conexión:

```env
DB_ENGINE=mysql
DB_HOST=localhost
DB_PORT=3306
DB_NAME=viajesaventuradb
DB_USER=root
DB_PASSWORD=
```

```
IMPORTANTE CAMBIAR EL PUERTO A 3308
```

Reemplazá `DB_USER` y `DB_PASSWORD` por las credenciales de tu instalación.
Con el entorno virtual activado, iniciá el programa utilizando el siguiente comando:

```
python src\main.py
```

La aplicación crea las tablas y carga los datos de prueba al iniciar.

Si quiere utilizar la cuenta de admin, Ingrese con el usuario "admin" con "admin123" de contraseña,
en cambio, si quiere utilizar la cuenta de cliente, Ingrese con el usuario "cliente1" con "cliente123" de contraseña.