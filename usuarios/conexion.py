import mysql.connector

def conectar():
    # conexion a la base de datos
    database = mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="",
        database="rc_consola",
        port=3306,
        #hase que los cambios en una base de datos se guarden en 
        # automatico sin necesida de ejecutar el commit
        autocommit=True
    )

    # cursor para las consultas
    cursor = database.cursor(buffered=True)

    return [database, cursor]
