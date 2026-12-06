import datetime
import usuarios.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class Evaluacion:

    def __init__(self, evidencia_id = "", usuario_id = "", asignador_id = "", asignacion_id = "", nota = "", observacion = "", cargo_id = ""):
        self.evidencia_id = evidencia_id
        self.usuario_id = usuario_id
        self.asignador_id = asignador_id
        self.asignacion_id = asignacion_id
        self.nota = nota
        self.observacion = observacion
        self.cargo_id = cargo_id

    # los 4 cargos fijos que evaluan la evidencia, salen del item
    def listarCargos(self):
        sql = """SELECT c.id, c.nombre FROM evidencias e
                INNER JOIN items_cargos ic ON ic.item_id = e.item_id
                INNER JOIN cargos c ON c.id = ic.cargo_id
                WHERE e.id = %s ORDER BY ic.id"""
        evidencia = (self.evidencia_id,)

        cursor.execute(sql, evidencia)
        result = cursor.fetchall()

        return result

    # personas del centro con ese cargo que aun no estan asignadas a la evidencia
    def listarEvaluadores(self):
        sql = """SELECT u.id, u.nombre, u.apellidos FROM evidencias e
                INNER JOIN autoevaluaciones au ON au.id = e.autoevaluacion_id
                INNER JOIN registros_calificados r ON r.id = au.registro_id
                INNER JOIN programas_centros pc ON pc.id = r.programa_centro_id
                INNER JOIN usuarios u ON u.centro_id = pc.centro_id
                LEFT JOIN asignaciones a ON a.evidencia_id = e.id AND a.usuario_id = u.id
                WHERE e.id = %s AND u.cargo_id = %s AND a.id IS NULL
                ORDER BY u.nombre"""
        datos = (self.evidencia_id, self.cargo_id)

        cursor.execute(sql, datos)
        result = cursor.fetchall()

        return result

    # los que ya estan asignados a la evidencia, quien los asigno y su nota
    def listarAsignados(self):
        sql = """SELECT u.nombre, u.apellidos, c.nombre, s.nombre, v.nota, c.id FROM asignaciones a
                INNER JOIN usuarios u ON u.id = a.usuario_id
                INNER JOIN cargos c ON c.id = u.cargo_id
                INNER JOIN usuarios s ON s.id = a.asignador_id
                LEFT JOIN evaluaciones v ON v.asignacion_id = a.id
                WHERE a.evidencia_id = %s ORDER BY a.id"""
        evidencia = (self.evidencia_id,)

        cursor.execute(sql, evidencia)
        result = cursor.fetchall()

        return result

    # guardar a quien se asigno y quien lo asigno
    def asignar(self):
        fecha = datetime.datetime.now()

        sql = "INSERT INTO asignaciones VALUES(null, %s, %s, %s, %s)"
        asignacion = (self.evidencia_id, self.usuario_id, self.asignador_id, fecha)

        # si ya estaba asignado sale error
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
                WHERE a.usuario_id = %s AND v.id IS NULL
                ORDER BY a.id"""
        usuario = (self.usuario_id,)

        cursor.execute(sql, usuario)
        result = cursor.fetchall()

        return result

    # buscar una evidencia pendiente
    def buscarPendiente(self):
        sql = """SELECT a.id, i.codigo, i.descripcion, e.nombre, e.archivo FROM asignaciones a
                INNER JOIN evidencias e ON e.id = a.evidencia_id
                INNER JOIN items i ON i.id = e.item_id
                LEFT JOIN evaluaciones v ON v.asignacion_id = a.id
                WHERE a.id = %s AND a.usuario_id = %s AND v.id IS NULL"""
        datos = (self.asignacion_id, self.usuario_id)

        cursor.execute(sql, datos)
        result = cursor.fetchone()

        return result

    # promedio de cada uno de los 4 cargos fijos de la evidencia y cuantas notas tiene
    def listarPromedios(self):
        sql = """SELECT c.nombre,
                (SELECT COUNT(v.id) FROM asignaciones a
                    INNER JOIN usuarios u ON u.id = a.usuario_id
                    INNER JOIN evaluaciones v ON v.asignacion_id = a.id
                    WHERE a.evidencia_id = e.id AND u.cargo_id = ic.cargo_id),
                (SELECT AVG(v.nota) FROM asignaciones a
                    INNER JOIN usuarios u ON u.id = a.usuario_id
                    INNER JOIN evaluaciones v ON v.asignacion_id = a.id
                    WHERE a.evidencia_id = e.id AND u.cargo_id = ic.cargo_id)
                FROM evidencias e
                INNER JOIN items_cargos ic ON ic.item_id = e.item_id
                INNER JOIN cargos c ON c.id = ic.cargo_id
                WHERE e.id = %s ORDER BY ic.id"""
        evidencia = (self.evidencia_id,)

        cursor.execute(sql, evidencia)
        result = cursor.fetchall()

        return result

    # guardar la nota
    def guardar(self):
        fecha = datetime.datetime.now()

        sql = "INSERT INTO evaluaciones VALUES(null, %s, %s, %s, %s)"
        evaluacion = (self.asignacion_id, self.nota, self.observacion, fecha)

        cursor.execute(sql, evaluacion)
        database.commit()

        return [cursor.rowcount, self]
