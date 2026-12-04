import datetime
import hashlib
import usuarios.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class Usuario:

    def __init__(self, nombre = "", apellidos = "", email = "", password = "", rol_id = "", cargo_id = None, centro_id = "", programa_id = None):
        self.nombre = nombre
        self.apellidos = apellidos
        self.email = email
        self.password = password
        self.rol_id = rol_id
        self.cargo_id = cargo_id
        self.centro_id = centro_id
        self.programa_id = programa_id

    def registrar(self):
        # fecha del sistema
        fecha = datetime.datetime.now()

        # cifrar contraseña
        cifrado = hashlib.sha256()
        cifrado.update(self.password.encode('utf8'))

        sql = "INSERT INTO usuarios VALUES(null, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
        usuario = (self.nombre, self.apellidos, self.email, cifrado.hexdigest(), fecha, self.rol_id, self.cargo_id, self.centro_id, self.programa_id)

        # si el email ya existe sale error
        try:
            cursor.execute(sql, usuario)
            database.commit()
            result = [cursor.rowcount, self]
        except:
            result = [0, self]

        return result

    def identificar(self):
        # consulta sql
        sql = "SELECT * FROM usuarios WHERE email = %s AND password = %s"

        # cifrar contraseña
        cifrado = hashlib.sha256()
        cifrado.update(self.password.encode('utf8'))

        # datos para consulta
        usuario = (self.email, cifrado.hexdigest())

        cursor.execute(sql, usuario)
        result = cursor.fetchone()

        return result

    def buscarRol(self):
        sql = "SELECT * FROM roles WHERE id = %s"
        rol = (self.rol_id,)

        cursor.execute(sql, rol)
        result = cursor.fetchone()

        return result

    def buscarCentro(self):
        sql = "SELECT * FROM centros WHERE id = %s"
        centro = (self.centro_id,)

        cursor.execute(sql, centro)
        result = cursor.fetchone()

        return result

    # aseguramiento de la calidad que ya tiene el centro (solo puede haber uno)
    def buscarAseguramiento(self):
        sql = "SELECT * FROM usuarios WHERE rol_id = 1 AND centro_id = %s"
        centro = (self.centro_id,)

        cursor.execute(sql, centro)
        result = cursor.fetchone()

        return result

    def listarRoles(self):
        cursor.execute("SELECT * FROM roles ORDER BY id")
        result = cursor.fetchall()

        return result

    def listarCargos(self):
        cursor.execute("SELECT * FROM cargos ORDER BY id")
        result = cursor.fetchall()

        return result

    def listarCentros(self):
        cursor.execute("SELECT * FROM centros ORDER BY id")
        result = cursor.fetchall()

        return result

    # programas que tiene el centro
    def listarProgramas(self):
        sql = """SELECT p.id, p.nombre FROM programas_centros pc
                INNER JOIN programas p ON p.id = pc.programa_id
                WHERE pc.centro_id = %s ORDER BY p.id"""
        centro = (self.centro_id,)

        cursor.execute(sql, centro)
        result = cursor.fetchall()

        return result
