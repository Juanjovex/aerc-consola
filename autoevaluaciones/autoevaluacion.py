import datetime
import usuarios.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class Autoevaluacion:

    def __init__(self, registro_id, usuario_id = "", numero = ""):
        self.registro_id = registro_id
        self.usuario_id = usuario_id
        self.numero = numero

    # abrir autoevaluacion con la fecha de hoy
    def guardar(self):
        self.fecha = datetime.datetime.now()

        sql = "INSERT INTO autoevaluaciones VALUES(null, %s, %s, %s, %s)"
        autoevaluacion = (self.registro_id, self.usuario_id, self.fecha, self.numero)

        # si ya existe sale error
        try:
            cursor.execute(sql, autoevaluacion)
            database.commit()
            result = [cursor.rowcount, self]
        except:
            result = [0, self]

        return result

    # buscar la autoevaluacion 1 o 2
    def buscar(self):
        sql = "SELECT * FROM autoevaluaciones WHERE registro_id = %s AND numero = %s"
        datos = (self.registro_id, self.numero)

        cursor.execute(sql, datos)
        result = cursor.fetchone()

        return result
