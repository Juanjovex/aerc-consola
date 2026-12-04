import usuarios.usuario as modelo
import usuarios.fecha as fecha
import registros_calificados.acciones
import autoevaluaciones.acciones
import evidencias.acciones
import evaluaciones.acciones

class Acciones:

    # registro de usuario
    def registro(self):
        print("\nOk!! Vamos a registrarte en el sistema...")

        nombre = input("¿Cual es tu nombre?: ")
        apellidos = input("¿Cuales son tus apellidos?: ")
        email = input("Digita tu email: ")
        password = input("Digita tu contraseña: ")

        lista = modelo.Usuario()

        # elegir el rol
        print("\n---------- ROLES ----------")
        roles = lista.listarRoles()
        for rol in roles:
            print(f"{rol[0]}. {rol[1]}")
        rol_id = input("Digita el numero de tu rol: ")

        # solo el evaluador tiene cargo
        cargo_id = None
        if rol_id == "2":
            print("\n---------- CARGOS ----------")
            cargos = lista.listarCargos()
            for cargo in cargos:
                print(f"{cargo[0]}. {cargo[1]}")
            cargo_id = input("Digita el numero de tu cargo: ")

        # elegir el centro
        print("\n---------- CENTROS ----------")
        centros = lista.listarCentros()
        for centro in centros:
            print(f"{centro[0]}. {centro[1]} - {centro[2]}")
        centro_id = input("Digita el numero de tu centro: ")

        # un centro solo tiene un aseguramiento de la calidad
        if rol_id == "1":
            centro = modelo.Usuario(centro_id = centro_id)
            aseguramiento = centro.buscarAseguramiento()

            if aseguramiento != None:
                print(f"\nEste centro ya tiene aseguramiento de la calidad: {aseguramiento[1]} {aseguramiento[2]}")
                print("Solo puede haber uno por centro!!")
                return None

        # aprendiz, instructor, egresado y coordinador academico dependen de un programa
        programa_id = None
        if cargo_id in ["1", "2", "3", "4"]:
            centro = modelo.Usuario(centro_id = centro_id)
            programas = centro.listarProgramas()

            if len(programas) == 0:
                print("\nEste centro no tiene programas registrados!!")
                return None

            print("\n---------- PROGRAMAS DEL CENTRO ----------")
            numeros = []
            for programa in programas:
                print(f"{programa[0]}. {programa[1]}")
                numeros.append(str(programa[0]))
            programa_id = input("Digita el numero de tu programa: ")

            if programa_id not in numeros:
                print("\nEse programa no esta en la lista!!")
                return None

        usuario = modelo.Usuario(nombre, apellidos, email, password, rol_id, cargo_id, centro_id, programa_id)
        registro = usuario.registrar()

        if registro[0] >= 1:
            print(f"\nPerfecto {registro[1].nombre}, te has registrado con el email {registro[1].email}")
        else:
            print("\nNo te has registrado correctamente!!")

    # login, segun el rol abre su menu
    def login(self):
        print("\nVale!! Identificate en el sistema...")

        email = input("Digita tu email: ")
        password = input("Digita tu contraseña: ")

        usuario = modelo.Usuario('', '', email, password)
        login = usuario.identificar()

        # login[6] es el rol y login[8] el centro
        if login != None:
            self.bienvenida(login)

            if login[6] == 1:
                self.menuAseguramiento(login)
            else:
                self.menuEvaluador(login)
        else:
            print("\nLogin incorrecto!! Intentalo mas tarde")

    # datos del usuario al entrar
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

    # menu de aseguramiento de la calidad
    def menuAseguramiento(self, usuario):
        print("""
        Acciones disponibles:
        1. Consultar programa
        2. Registrar resolucion de registro calificado
        3. Abrir autoevaluacion
        4. Subir evidencias
        5. Asignar evaluador
        6. Ver resultados
        7. Salir
        """)

        accion = input("Digita el numero de la opcion: ")
        hazEl = registros_calificados.acciones.Acciones()

        if accion == "1":
            # programa, centro y como va
            programa = hazEl.elegirPrograma()
            if programa != None:
                programa_centro = hazEl.elegirCentro(programa)
                if programa_centro != None:
                    hazEl.consultar(programa, programa_centro)
            self.menuAseguramiento(usuario)
        elif accion == "2":
            hazEl.registrar(usuario)
            self.menuAseguramiento(usuario)
        elif accion == "3":
            # abre la autoevaluacion y muestra sus 9 condiciones
            autoevaluacion = autoevaluaciones.acciones.Acciones().abrir(usuario)
            if autoevaluacion != None:
                evidencias.acciones.Acciones().condiciones(usuario, autoevaluacion)
            self.menuAseguramiento(usuario)
        elif accion == "4":
            # sigue subiendo evidencias a una autoevaluacion ya abierta
            print(f"\nOk {usuario[1]}!! Vamos a subir evidencias...")
            autoevaluacion = autoevaluaciones.acciones.Acciones().elegir()
            if autoevaluacion != None:
                evidencias.acciones.Acciones().condiciones(usuario, autoevaluacion)
            self.menuAseguramiento(usuario)
        elif accion == "5":
            evaluacion = evaluaciones.acciones.Acciones()
            evaluacion.asignar(usuario)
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

    # menu del evaluador
    def menuEvaluador(self, usuario):
        print("""
        Acciones disponibles:
        1. Ver evidencias pendientes
        2. Evaluar evidencia
        3. Salir
        """)

        accion = input("Digita el numero de la opcion: ")
        hazEl = evaluaciones.acciones.Acciones()

        if accion == "1":
            hazEl.pendientes(usuario)
            self.menuEvaluador(usuario)
        elif accion == "2":
            hazEl.evaluar(usuario)
            self.menuEvaluador(usuario)
        elif accion == "3":
            print(f"\nOk {usuario[1]}, hasta pronto!!!...")
            exit()
        else:
            print("\nEsa opcion no existe!!")
            self.menuEvaluador(usuario)
