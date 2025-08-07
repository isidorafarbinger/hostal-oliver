import mysql.connector
from mysql.connector import Error

def create_database():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password=''
        )

        if connection.is_connected():
            cursor = connection.cursor()
            cursor.execute("CREATE DATABASE IF NOT EXISTS hotel_db")
            print("Base de datos 'hotel_db' creada o ya existe.")
            cursor.execute("USE hotel_db")

            cursor.execute("""
            CREATE TABLE IF NOT EXISTS clientes (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nombre VARCHAR(100) NOT NULL,
                apellido VARCHAR(100) NOT NULL,
                email VARCHAR(100) UNIQUE,
                telefono VARCHAR(20),
                fecha_nacimiento DATE,
                fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """)
            print("Tabla 'clientes' creada o ya existe.")

    except Error as e:
        print(f"Error al conectar a MySQL: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
            print("Conexión a MySQL cerrada.")

    #crear cliente
def crear_tabla_clientes():
    conexion = conectar_db()
    if conexion:
        cursor = conexion.cursor()
        try:
            sql_create_table = """
            CREATE TABLE IF NOT EXISTS clientes (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nombre VARCHAR(100) NOT NULL,
                apellido VARCHAR(100) NOT NULL,
                telefono INT,
                rut VARCHAR(50)
            );
            """
            cursor.execute(sql_create_table)
            print("Tabla 'clientes' creada exitosamente o ya existe.")
            conexion.commit()  # Confirma los cambios en la base de datos
        except mysql.connector.Error as err:
            print(f"Error al crear la tabla: {err}")
        finally:
            cursor.close()
            conexion.close()

#mostrar cliente

def mostrar_clientes():
    conexion = conectar_db()
    if conexion:
        cursor = conexion.cursor()
        try:
            sql_select_table = """ SELECT * FROM clientes WHERE nombre= %s
            """
            cursor.execute(sql_select_table)
            print("cliente mostrado exitosamente")
            conexion.commit()  # Confirma los cambios en la base de datos
        except mysql.connector.Error as err:
            print(f"Error al encontrar cliente: {err}")
        finally:
            cursor.close()
            conexion.close()


#eliminar cliente

def eliminar_clientes():
    conexion = conectar_db()
    if conexion:
        cursor = conexion.cursor()
        try:
            sql_delete_table = """ DELETE * FROM clientes WHERE nombre= %s
            """
            cursor.execute(sql_delete_table)
            print("cliente eliminado exitosamente")
            conexion.commit()  # Confirma los cambios en la base de datos
        except mysql.connector.Error as err:
            print(f"Error al eliminar cliente: {err}")
        finally:
            cursor.close()
            conexion.close()


#editar cliente

def editar_clientes():
    conexion = conectar_db()
    if conexion:
        cursor = conexion.cursor()
        try:
            sql_edit_table = """ DELETE * FROM clientes WHERE nombre= %s
            """
            cursor.execute(sql_edit_table)
            print("cliente eliminado exitosamente")
            conexion.commit()  # Confirma los cambios en la base de datos
        except mysql.connector.Error as err:
            print(f"Error al eliminar cliente: {err}")
        finally:
            cursor.close()
            conexion.close()
