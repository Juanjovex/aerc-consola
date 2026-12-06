import datetime
import usuarios.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class Autoevaluacion:

    def __init__(self, registro_id, usuario_id = "", autoevaluacion_id = ""):
        self.registro_id = registro_id
        self.usuario_id = usuario_id
        self.autoevaluacion_id = autoevaluacion_id

    # abrir autoevaluacion con la fecha de hoy
    def guardar(self):
        self.fecha = datetime.datetime.now()

        sql = "INSERT INTO autoevaluaciones VALUES(null, %s, %s, %s)"
        autoevaluacion = (self.registro_id, self.usuario_id, self.fecha)

        # si sale error no se guarda
        try:
            cursor.execute(sql, autoevaluacion)
            database.commit()

            # id de la autoevaluacion que se acaba de abrir
            self.autoevaluacion_id = cursor.lastrowid
            result = [cursor.rowcount, self]
        except:
            result = [0, self]

        return result

    # buscar la autoevaluacion, el numero 1 o 2 sale de contar las que se abrieron antes
    def buscar(self):
        sql = """SELECT a.*, (SELECT COUNT(*) FROM autoevaluaciones b
                WHERE b.registro_id = a.registro_id AND b.id <= a.id)
                FROM autoevaluaciones a WHERE a.id = %s"""
        datos = (self.autoevaluacion_id,)

        cursor.execute(sql, datos)
        result = cursor.fetchone()

        return result
