import usuarios.usuario as modelo
import usuarios.fecha as fecha

class Acciones:

    def registro(self):
        print("\nOk!! Vamos a registrarte en el sistema...")

        nombre = input("¿Cual es tu nombre?: ")
        apellidos = input("¿Cuales son tus apellidos?: ")
        email = input("Digita tu email: ")
        password = input("Digita tu contraseña: ")

        lista = modelo.Usuario()

        # Elegir el rol
        print("\n---------- ROLES ----------")
        roles = lista.listarRoles()
        for rol in roles:
            print(f"{rol[0]}. {rol[1]}")
        rol_id = input("Digita el numero de tu rol: ")

        # Solo el evaluador tiene cargo
        cargo_id = None
        if rol_id == "2":
            print("\n---------- CARGOS ----------")
            cargos = lista.listarCargos()
            for cargo in cargos:
                print(f"{cargo[0]}. {cargo[1]}")
            cargo_id = input("Digita el numero de tu cargo: ")

        # Elegir el centro de formacion
        print("\n---------- CENTROS ----------")
        centros = lista.listarCentros()
        for centro in centros:
            print(f"{centro[0]}. {centro[1]} - {centro[2]}")
        centro_id = input("Digita el numero de tu centro: ")

        usuario = modelo.Usuario(nombre, apellidos, email, password, rol_id, cargo_id, centro_id)
        registro = usuario.registrar()

        if registro[0] >= 1:
            print(f"\nPerfecto {registro[1].nombre}, te has registrado con el email {registro[1].email}")
        else:
            print("\nNo te has registrado correctamente!!")

    def login(self):
        print("\nVale!! Identificate en el sistema...")

        email = input("Digita tu email: ")
        password = input("Digita tu contraseña: ")

        usuario = modelo.Usuario('', '', email, password)
        login = usuario.identificar()

        # login: 0=id, 1=nombre, 2=apellidos, 3=email, 4=password, 5=fecha, 6=rol_id, 7=cargo_id, 8=centro_id
        if login != None:
            self.bienvenida(login)

            if login[6] == 1:
                self.menuAseguramiento(login)
            else:
                self.menuEvaluador(login)
        else:
            print("\nLogin incorrecto!! Intentalo mas tarde")

    def bienvenida(self, usuario):
        datos = modelo.Usuario('', '', '', '', usuario[6], None, usuario[8])
        rol = datos.buscarRol()
        centro = datos.buscarCentro()

        print("\n****************************************************")
        print(f"Bienvenid@ {rol[1]}")
        print(f"Nombre: {usuario[1]} {usuario[2]}")
        print(f"Centro: {centro[1]}")
        print(f"Regional: {centro[2]}")
        print(fecha.fechaHoy())
        print("****************************************************")

    def menuAseguramiento(self, usuario):
        print("""
        Acciones disponibles:
        -abrir autoevaluacion (abrir)
        -subir evidencias (subir)
        -asignar evaluador (asignar)
        -salir (salir)
        """)

        accion = input("¿Que quieres hacer?: ")

        if accion == "salir":
            print(f"\nOk {usuario[1]}, hasta pronto!!!...")
            exit()
        else:
            print("\nEsa accion no existe!!")
            self.menuAseguramiento(usuario)

    def menuEvaluador(self, usuario):
        print("""
        Acciones disponibles:
        - Salir (salir)
        """)

        accion = input("¿Que quieres hacer?: ")

        if accion == "salir":
            print(f"\nOk {usuario[1]}, hasta pronto!!!...")
            exit()
        else:
            print("\nEsa accion no existe!!")
            self.menuEvaluador(usuario)
