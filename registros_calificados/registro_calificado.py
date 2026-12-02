import usuarios.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class RegistroCalificado:

    def __init__(self, programa_id = "", centro_id = "", numero = "", fecha_inicio = ""):
        self.programa_id = programa_id
        self.centro_id = centro_id
        self.numero = numero
        self.fecha_inicio = fecha_inicio

    # Guarda el registro calificado; la fecha de fin es 7 años despues del inicio
    def guardar(self):
        sql = "INSERT INTO registros_calificados VALUES(null, %s, %s, %s, %s, DATE_ADD(%s, INTERVAL 7 YEAR))"
        registro = (self.programa_id, self.centro_id, self.numero, self.fecha_inicio, self.fecha_inicio)

        # Si el numero ya existe, la base de datos genera un error
        try:
            cursor.execute(sql, registro)
            database.commit()
            result = [cursor.rowcount, self]
        except:
            result = [0, self]

        return result

    # Busca programas por una parte del nombre (vacio trae todos)
    def buscarProgramas(self, texto):
        sql = "SELECT * FROM programas WHERE nombre LIKE %s ORDER BY id"
        programa = (f"%{texto}%",)

        cursor.execute(sql, programa)
        result = cursor.fetchall()

        return result

    # Trae un solo programa por su id
    def buscarPrograma(self):
        sql = "SELECT * FROM programas WHERE id = %s"
        programa = (self.programa_id,)

        cursor.execute(sql, programa)
        result = cursor.fetchone()

        return result

    # Registros calificados de un programa en el centro del usuario
    def listar(self):
        sql = "SELECT * FROM registros_calificados WHERE programa_id = %s AND centro_id = %s ORDER BY fecha_inicio DESC"
        registro = (self.programa_id, self.centro_id)

        cursor.execute(sql, registro)
        result = cursor.fetchall()

        return result
