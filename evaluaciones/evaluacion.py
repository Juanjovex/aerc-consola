import datetime
import usuarios.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class Evaluacion:

    def __init__(self, evidencia_id = "", evaluador_id = "", asignador_id = "", asignacion_id = "", nota = "", observacion = "", orden = ""):
        self.evidencia_id = evidencia_id
        self.evaluador_id = evaluador_id
        self.asignador_id = asignador_id
        self.asignacion_id = asignacion_id
        self.nota = nota
        self.observacion = observacion
        self.orden = orden

    # evaluadores del centro con alguno de los 3 cargos del item
    # si el evaluador tiene programa, solo evalua su programa
    def listarEvaluadores(self):
        sql = """SELECT u.id, u.nombre, u.apellidos, c.nombre FROM usuarios u
                INNER JOIN cargos c ON c.id = u.cargo_id
                INNER JOIN items_cargos ic ON ic.cargo_id = u.cargo_id
                INNER JOIN evidencias e ON e.item_id = ic.item_id
                INNER JOIN autoevaluaciones a ON a.id = e.autoevaluacion_id
                INNER JOIN registros_calificados r ON r.id = a.registro_id
                INNER JOIN programas_centros pc ON pc.id = r.programa_centro_id
                WHERE e.id = %s AND u.rol_id = 2 AND u.centro_id = pc.centro_id
                AND (u.programa_id IS NULL OR u.programa_id = pc.programa_id)
                ORDER BY c.nombre, u.nombre"""
        evidencia = (self.evidencia_id,)

        cursor.execute(sql, evidencia)
        result = cursor.fetchall()

        return result

    # los que ya estan asignados
    def listarAsignados(self):
        sql = """SELECT u.nombre, u.apellidos, c.nombre, v.nota, a.orden FROM asignaciones a
                INNER JOIN usuarios u ON u.id = a.evaluador_id
                INNER JOIN cargos c ON c.id = u.cargo_id
                LEFT JOIN evaluaciones v ON v.asignacion_id = a.id
                WHERE a.evidencia_id = %s ORDER BY a.orden"""
        evidencia = (self.evidencia_id,)

        cursor.execute(sql, evidencia)
        result = cursor.fetchall()

        return result

    # asignar evaluador en su puesto (orden del 1 al 4)
    def asignar(self):
        fecha = datetime.datetime.now()

        sql = "INSERT INTO asignaciones VALUES(null, %s, %s, %s, %s, %s)"
        asignacion = (self.evidencia_id, self.evaluador_id, self.asignador_id, fecha, self.orden)

        # si ya esta asignado o el puesto esta ocupado sale error
        try:
            cursor.execute(sql, asignacion)
            database.commit()
            result = [cursor.rowcount, self]
        except:
            result = [0, self]

        return result

    # evidencias que le faltan por calificar
    def listarPendientes(self):
        sql = """SELECT a.id, i.codigo, p.nombre, c.nombre, e.nombre FROM asignaciones a
                INNER JOIN evidencias e ON e.id = a.evidencia_id
                INNER JOIN items i ON i.id = e.item_id
                INNER JOIN autoevaluaciones au ON au.id = e.autoevaluacion_id
                INNER JOIN registros_calificados r ON r.id = au.registro_id
                INNER JOIN programas_centros pc ON pc.id = r.programa_centro_id
                INNER JOIN programas p ON p.id = pc.programa_id
                INNER JOIN centros c ON c.id = pc.centro_id
                LEFT JOIN evaluaciones v ON v.asignacion_id = a.id
                WHERE a.evaluador_id = %s AND v.id IS NULL
                ORDER BY a.id"""
        evaluador = (self.evaluador_id,)

        cursor.execute(sql, evaluador)
        result = cursor.fetchall()

        return result

    # buscar una evidencia pendiente
    def buscarPendiente(self):
        sql = """SELECT a.id, i.codigo, i.descripcion, e.nombre, e.archivo FROM asignaciones a
                INNER JOIN evidencias e ON e.id = a.evidencia_id
                INNER JOIN items i ON i.id = e.item_id
                LEFT JOIN evaluaciones v ON v.asignacion_id = a.id
                WHERE a.id = %s AND a.evaluador_id = %s AND v.id IS NULL"""
        datos = (self.asignacion_id, self.evaluador_id)

        cursor.execute(sql, datos)
        result = cursor.fetchone()

        return result

    # guardar la nota
    def guardar(self):
        fecha = datetime.datetime.now()

        sql = "INSERT INTO evaluaciones VALUES(null, %s, %s, %s, %s)"
        evaluacion = (self.asignacion_id, self.nota, self.observacion, fecha)

        cursor.execute(sql, evaluacion)
        database.commit()

        return [cursor.rowcount, self]
