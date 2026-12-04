import datetime
import usuarios.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class Evidencia:

    def __init__(self, autoevaluacion_id = "", item_id = "", nombre = "", archivo = "", usuario_id = "", condicion_id = ""):
        self.autoevaluacion_id = autoevaluacion_id
        self.item_id = item_id
        self.nombre = nombre
        self.archivo = archivo
        self.usuario_id = usuario_id
        self.condicion_id = condicion_id

    # guardar evidencia con la fecha de hoy
    def guardar(self):
        self.fecha = datetime.datetime.now()

        sql = "INSERT INTO evidencias VALUES(null, %s, %s, %s, %s, %s, %s)"
        evidencia = (self.autoevaluacion_id, self.item_id, self.nombre, self.archivo, self.fecha, self.usuario_id)

        # si el item ya tiene evidencia en esta autoevaluacion sale error
        try:
            cursor.execute(sql, evidencia)
            database.commit()

            # id de la evidencia que se acaba de guardar
            self.id = cursor.lastrowid
            result = [cursor.rowcount, self]
        except:
            result = [0, self]

        return result

    # las 9 condiciones
    def listarCondiciones(self):
        cursor.execute("SELECT * FROM condiciones ORDER BY id")
        result = cursor.fetchall()

        return result

    # buscar una condicion
    def buscarCondicion(self):
        sql = "SELECT * FROM condiciones WHERE id = %s"
        condicion = (self.condicion_id,)

        cursor.execute(sql, condicion)
        result = cursor.fetchone()

        return result

    # items de una condicion
    def listarItems(self):
        sql = "SELECT id, codigo FROM items WHERE condicion_id = %s ORDER BY id"
        condicion = (self.condicion_id,)

        cursor.execute(sql, condicion)
        result = cursor.fetchall()

        return result

    # buscar un item
    def buscarItem(self):
        sql = "SELECT * FROM items WHERE id = %s"
        item = (self.item_id,)

        cursor.execute(sql, item)
        result = cursor.fetchone()

        return result

    # evidencias de la autoevaluacion
    def listar(self):
        sql = """SELECT e.id, i.codigo, e.nombre, e.archivo FROM evidencias e
                INNER JOIN items i ON i.id = e.item_id
                WHERE e.autoevaluacion_id = %s ORDER BY i.id"""
        autoevaluacion = (self.autoevaluacion_id,)

        cursor.execute(sql, autoevaluacion)
        result = cursor.fetchall()

        return result
