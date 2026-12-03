import usuarios.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class RegistroCalificado:

    def __init__(self, programa_id = "", centro_id = "", numero = "", fecha_inicio = "", programa_centro_id = ""):
        self.programa_id = programa_id
        self.centro_id = centro_id
        self.numero = numero
        self.fecha_inicio = fecha_inicio
        self.programa_centro_id = programa_centro_id

    # Guarda el registro calificado; la fecha de fin es 7 años despues del inicio
    def guardar(self):
        sql = "INSERT INTO registros_calificados VALUES(null, %s, %s, %s, DATE_ADD(%s, INTERVAL 7 YEAR))"
        registro = (self.programa_centro_id, self.numero, self.fecha_inicio, self.fecha_inicio)

        # Si el numero ya existe, la base de datos genera un error
        try:
            cursor.execute(sql, registro)
            database.commit()
            result = [cursor.rowcount, self]
        except:
            result = [0, self]

        return result

    # Trae todos los programas de la base de datos
    def listarProgramas(self):
        cursor.execute("SELECT * FROM programas ORDER BY id")
        result = cursor.fetchall()

        return result

    # Trae un solo programa por su id
    def buscarPrograma(self):
        sql = "SELECT * FROM programas WHERE id = %s"
        programa = (self.programa_id,)

        cursor.execute(sql, programa)
        result = cursor.fetchone()

        return result

    # Centros que dictan el programa
    def listarCentros(self):
        sql = """SELECT c.id, c.nombre, c.regional FROM programas_centros pc
                INNER JOIN centros c ON c.id = pc.centro_id
                WHERE pc.programa_id = %s ORDER BY c.id"""
        programa = (self.programa_id,)

        cursor.execute(sql, programa)
        result = cursor.fetchall()

        return result

    # Busca el programa en un centro
    def buscarProgramaCentro(self):
        sql = """SELECT pc.id, c.nombre, c.regional FROM programas_centros pc
                INNER JOIN centros c ON c.id = pc.centro_id
                WHERE pc.programa_id = %s AND pc.centro_id = %s"""
        datos = (self.programa_id, self.centro_id)

        cursor.execute(sql, datos)
        result = cursor.fetchone()

        return result

    # Agrega el programa a un centro
    def agregarProgramaCentro(self):
        sql = "INSERT INTO programas_centros VALUES(null, %s, %s)"
        datos = (self.programa_id, self.centro_id)

        cursor.execute(sql, datos)
        database.commit()

        return cursor.lastrowid

    # Registros calificados del programa en el centro (el mas nuevo primero)
    # Tambien calcula la fecha limite para renovar (6 años menos 1 dia)
    # y la fecha desde la que hay que avisar (año y medio antes de que venza)
    def listar(self):
        sql = """SELECT id, numero, fecha_inicio, fecha_fin,
                DATE_SUB(DATE_ADD(fecha_inicio, INTERVAL 6 YEAR), INTERVAL 1 DAY),
                DATE_SUB(fecha_fin, INTERVAL 18 MONTH)
                FROM registros_calificados
                WHERE programa_centro_id = %s
                ORDER BY fecha_inicio DESC"""
        registro = (self.programa_centro_id,)

        cursor.execute(sql, registro)
        result = cursor.fetchall()

        return result

    # Autoevaluaciones que se han hecho a un registro calificado
    def listarAutoevaluaciones(self, registro_id):
        sql = "SELECT * FROM autoevaluaciones WHERE registro_id = %s ORDER BY fecha"
        registro = (registro_id,)

        cursor.execute(sql, registro)
        result = cursor.fetchall()

        return result

    # Cuenta las evidencias y las evaluaciones de una autoevaluacion
    # Devuelve [evidencias, pendientes, evaluadas]
    def contarAutoevaluacion(self, autoevaluacion_id):
        datos = (autoevaluacion_id,)

        cursor.execute("SELECT COUNT(*) FROM evidencias WHERE autoevaluacion_id = %s", datos)
        evidencias = cursor.fetchone()[0]

        cursor.execute("""SELECT COUNT(*) FROM evaluaciones WHERE estado = 'Pendiente'
                       AND evidencia_id IN (SELECT id FROM evidencias WHERE autoevaluacion_id = %s)""", datos)
        pendientes = cursor.fetchone()[0]

        cursor.execute("""SELECT COUNT(*) FROM evaluaciones WHERE estado = 'Evaluada'
                       AND evidencia_id IN (SELECT id FROM evidencias WHERE autoevaluacion_id = %s)""", datos)
        evaluadas = cursor.fetchone()[0]

        return [evidencias, pendientes, evaluadas]
