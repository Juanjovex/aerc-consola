import datetime
import hashlib
import usuarios.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class Usuario:

    def __init__(self, nombre = "", apellidos = "", email = "", password = "", cargo_id = None, centro_id = ""):
        self.nombre = nombre
        self.apellidos = apellidos
        self.email = email
        self.password = password
        self.cargo_id = cargo_id
        self.centro_id = centro_id

    def registrar(self):
        # fecha del sistema
        fecha = datetime.datetime.now()

        # cifrar contraseña
        cifrado = hashlib.sha256()
        cifrado.update(self.password.encode('utf8'))

        sql = "INSERT INTO usuarios VALUES(null, %s, %s, %s, %s, %s, %s, %s)"
        usuario = (self.nombre, self.apellidos, self.email, cifrado.hexdigest(), fecha, self.cargo_id, self.centro_id)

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

    def buscarCargo(self):
        sql = "SELECT * FROM cargos WHERE id = %s"
        cargo = (self.cargo_id,)

        cursor.execute(sql, cargo)
        result = cursor.fetchone()

        return result

    def buscarCentro(self):
        sql = "SELECT * FROM centros WHERE id = %s"
        centro = (self.centro_id,)

        cursor.execute(sql, centro)
        result = cursor.fetchone()

        return result

    # persona que ya tiene ese cargo en el centro
    def buscarCargoCentro(self):
        sql = "SELECT * FROM usuarios WHERE cargo_id = %s AND centro_id = %s"
        datos = (self.cargo_id, self.centro_id)

        cursor.execute(sql, datos)
        result = cursor.fetchone()

        return result

    def listarCargos(self):
        cursor.execute("SELECT * FROM cargos ORDER BY id")
        result = cursor.fetchall()

        return result

    def listarCentros(self):
        cursor.execute("SELECT * FROM centros ORDER BY id")
        result = cursor.fetchall()

        return result
