import usuarios.usuario as modelo
import usuarios.fecha as fecha
import registros_calificados.acciones

class Acciones:

    # Pide los datos y registra un usuario nuevo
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

    # Pide email y contraseña, y abre el menu segun el rol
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

    # Muestra el rol, el nombre, el centro, la regional y la fecha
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

    # Menu del rol aseguramiento de la calidad (administrador)
    def menuAseguramiento(self, usuario):
        print("""
        Acciones disponibles:
        1. Consultar programa
        2. Agregar registro calificado
        3. Abrir autoevaluacion
        4. Subir evidencias
        5. Asignar evaluador
        6. Ver resultados
        7. Salir
        """)

        accion = input("Digita el numero de la opcion: ")
        hazEl = registros_calificados.acciones.Acciones()

        if accion == "1":
            # Primero se elige el programa y despues que se quiere ver de el
            programa = hazEl.elegirPrograma()
            if programa != None:
                self.menuPrograma(usuario, programa)
            self.menuAseguramiento(usuario)
        elif accion == "2":
            hazEl.agregar(usuario)
            self.menuAseguramiento(usuario)
        elif accion == "3":
            print("\nVamos a abrir una autoevaluacion...")
            self.menuAseguramiento(usuario)
        elif accion == "4":
            print("\nVamos a subir una evidencia...")
            self.menuAseguramiento(usuario)
        elif accion == "5":
            print("\nVamos a asignar evaluadores...")
            self.menuAseguramiento(usuario)
        elif accion == "6":
            print("\nVamos a ver los resultados...")
            self.menuAseguramiento(usuario)
        elif accion == "7":
            print(f"\nOk {usuario[1]}, hasta pronto!!!...")
            exit()
        else:
            print("\nEsa opcion no existe!!")
            self.menuAseguramiento(usuario)

    # Menu que sale cuando se consulta un programa de formacion
    def menuPrograma(self, usuario, programa):
        print(f"""
        Consultar programa: {programa[1]}
        1. Ver registro calificado
        2. Ver autoevaluaciones y su estado
        3. Ver alerta de renovacion
        4. Volver al menu principal
        """)

        accion = input("Digita el numero de la opcion: ")
        hazEl = registros_calificados.acciones.Acciones()

        if accion == "1":
            hazEl.consultar(usuario, programa)
            self.menuPrograma(usuario, programa)
        elif accion == "2":
            print("\nVamos a ver las autoevaluaciones...")
            self.menuPrograma(usuario, programa)
        elif accion == "3":
            print("\nVamos a ver si ya toca pedir la renovacion...")
            self.menuPrograma(usuario, programa)
        elif accion == "4":
            print("\nVolviendo al menu principal...")
        else:
            print("\nEsa opcion no existe!!")
            self.menuPrograma(usuario, programa)

    # Menu del rol evaluador
    def menuEvaluador(self, usuario):
        print("""
        Acciones disponibles:
        1. Ver evidencias pendientes
        2. Evaluar evidencia
        3. Salir
        """)

        accion = input("Digita el numero de la opcion: ")

        if accion == "1":
            print("\nVamos a ver cuantas evidencias te faltan...")
            self.menuEvaluador(usuario)
        elif accion == "2":
            print("\nVamos a evaluar una evidencia...")
            self.menuEvaluador(usuario)
        elif accion == "3":
            print(f"\nOk {usuario[1]}, hasta pronto!!!...")
            exit()
        else:
            print("\nEsa opcion no existe!!")
            self.menuEvaluador(usuario)
