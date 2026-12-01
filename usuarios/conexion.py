import mysql.connector

def conectar():
    # Conexion a la base de datos
    database = mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="",
        database="rc_consola",
        port=3306
    )

    # Cursor para ejecutar las consultas
    cursor = database.cursor(buffered=True)

    return [database, cursor]
