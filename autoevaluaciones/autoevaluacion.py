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

    # Abre la autoevaluacion con la fecha y hora de ahora
    def guardar(self):
        self.fecha = datetime.datetime.now()

        sql = "INSERT INTO autoevaluaciones VALUES(null, %s, %s, %s, %s)"
        autoevaluacion = (self.registro_id, self.usuario_id, self.fecha, self.numero)

        # Si esa autoevaluacion ya existe, la base de datos genera un error
        try:
            cursor.execute(sql, autoevaluacion)
            database.commit()
            result = [cursor.rowcount, self]
        except:
            result = [0, self]

        return result
