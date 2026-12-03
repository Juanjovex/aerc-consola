import datetime
import usuarios.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class RegistroCalificado:

    def __init__(self, programa_id = "", centro_id = "", numero = "", programa_centro_id = ""):
        self.programa_id = programa_id
        self.centro_id = centro_id
        self.numero = numero
        self.programa_centro_id = programa_centro_id

    # guardar la resolucion con la fecha de hoy, vence en 7 años
    def guardar(self):
        self.fecha_inicio = datetime.datetime.now()

        sql = "INSERT INTO registros_calificados VALUES(null, %s, %s, %s, DATE_ADD(%s, INTERVAL 7 YEAR))"
        registro = (self.programa_centro_id, self.numero, self.fecha_inicio, self.fecha_inicio)

        # si la resolucion ya existe sale error
        try:
            cursor.execute(sql, registro)
            database.commit()
            result = [cursor.rowcount, self]
        except:
            result = [0, self]

        return result

    # todos los programas
    def listarProgramas(self):
        cursor.execute("SELECT * FROM programas ORDER BY id")
        result = cursor.fetchall()

        return result

    # buscar un programa
    def buscarPrograma(self):
        sql = "SELECT * FROM programas WHERE id = %s"
        programa = (self.programa_id,)

        cursor.execute(sql, programa)
        result = cursor.fetchone()

        return result

    # todos los centros
    def listarCentrosFormacion(self):
        cursor.execute("SELECT * FROM centros ORDER BY id")
        result = cursor.fetchall()

        return result

    # buscar un centro
    def buscarCentro(self):
        sql = "SELECT * FROM centros WHERE id = %s"
        centro = (self.centro_id,)

        cursor.execute(sql, centro)
        result = cursor.fetchone()

        return result

    # centros que dictan el programa
    def listarCentros(self):
        sql = """SELECT c.id, c.nombre, c.regional FROM programas_centros pc
                INNER JOIN centros c ON c.id = pc.centro_id
                WHERE pc.programa_id = %s ORDER BY c.id"""
        programa = (self.programa_id,)

        cursor.execute(sql, programa)
        result = cursor.fetchall()

        return result

    # buscar el programa en un centro
    def buscarProgramaCentro(self):
        sql = """SELECT pc.id, c.nombre, c.regional FROM programas_centros pc
                INNER JOIN centros c ON c.id = pc.centro_id
                WHERE pc.programa_id = %s AND pc.centro_id = %s"""
        datos = (self.programa_id, self.centro_id)

        cursor.execute(sql, datos)
        result = cursor.fetchone()

        return result

    # agregar el programa al centro
    def agregarProgramaCentro(self):
        sql = "INSERT INTO programas_centros VALUES(null, %s, %s)"
        datos = (self.programa_id, self.centro_id)

        cursor.execute(sql, datos)
        database.commit()

        return cursor.lastrowid

    # registros del programa en el centro con las fechas de las alertas
    def listar(self):
        sql = """SELECT id, numero, fecha_inicio, fecha_fin,
                DATE_ADD(fecha_inicio, INTERVAL 30 MONTH),
                DATE_ADD(fecha_inicio, INTERVAL 5 YEAR),
                DATE_SUB(fecha_fin, INTERVAL 18 MONTH),
                DATE_SUB(DATE_ADD(fecha_inicio, INTERVAL 6 YEAR), INTERVAL 1 DAY)
                FROM registros_calificados
                WHERE programa_centro_id = %s
                ORDER BY fecha_inicio DESC"""
        registro = (self.programa_centro_id,)

        cursor.execute(sql, registro)
        result = cursor.fetchall()

        return result

    # autoevaluaciones del registro calificado
    def listarAutoevaluaciones(self, registro_id):
        sql = "SELECT * FROM autoevaluaciones WHERE registro_id = %s ORDER BY numero"
        registro = (registro_id,)

        cursor.execute(sql, registro)
        result = cursor.fetchall()

        return result

    # cuenta evidencias, pendientes y evaluadas
    def contarAutoevaluacion(self, autoevaluacion_id):
        datos = (autoevaluacion_id,)

        cursor.execute("SELECT COUNT(*) FROM evidencias WHERE autoevaluacion_id = %s", datos)
        evidencias = cursor.fetchone()[0]

        cursor.execute("""SELECT COUNT(*) FROM asignaciones a
                       INNER JOIN evidencias e ON e.id = a.evidencia_id
                       LEFT JOIN evaluaciones v ON v.asignacion_id = a.id
                       WHERE e.autoevaluacion_id = %s AND v.id IS NULL""", datos)
        pendientes = cursor.fetchone()[0]

        cursor.execute("""SELECT COUNT(*) FROM evaluaciones v
                       INNER JOIN asignaciones a ON a.id = v.asignacion_id
                       INNER JOIN evidencias e ON e.id = a.evidencia_id
                       WHERE e.autoevaluacion_id = %s""", datos)
        evaluadas = cursor.fetchone()[0]

        return [evidencias, pendientes, evaluadas]
