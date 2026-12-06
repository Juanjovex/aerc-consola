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

        # elegir el cargo, todos tienen cargo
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

        datos = modelo.Usuario(cargo_id = cargo_id, centro_id = centro_id)
        cargo = datos.buscarCargo()

        if cargo == None:
            print("\nEse cargo no existe!!")
            return None

        # aprendiz, instructor, egresado y coordinador academico (1 al 4) pueden ser varios
        # los demas cargos son uno solo por centro
        if cargo_id not in ["1", "2", "3", "4"]:
            ocupado = datos.buscarCargoCentro()

            if ocupado != None:
                print(f"\nEste centro ya tiene {cargo[1]}: {ocupado[1]} {ocupado[2]}")
                print("Solo puede haber uno por centro!!")
                return None

        usuario = modelo.Usuario(nombre, apellidos, email, password, cargo_id, centro_id)
        registro = usuario.registrar()

        if registro[0] >= 1:
            print(f"\nPerfecto {registro[1].nombre}, te has registrado con el email {registro[1].email}")
        else:
            print("\nNo te has registrado correctamente!!")

    # login, segun el cargo abre su menu
    def login(self):
        print("\nVale!! Identificate en el sistema...")

        email = input("Digita tu email: ")
        password = input("Digita tu contraseña: ")

        usuario = modelo.Usuario('', '', email, password)
        login = usuario.identificar()

        # login[6] es el cargo y login[7] el centro
        if login != None:
            self.bienvenida(login)

            # el cargo 8 es aseguramiento de la calidad, los demas son evaluadores
            # aviso de las evidencias que tiene por evaluar
            evaluaciones.acciones.Acciones().alerta(login)

            if login[6] == 8:
                self.menuAseguramiento(login)
            else:
                self.menuEvaluador(login)
        else:
            print("\nLogin incorrecto!! Intentalo mas tarde")

    # datos del usuario al entrar
    def bienvenida(self, usuario):
        datos = modelo.Usuario(cargo_id = usuario[6], centro_id = usuario[7])
        cargo = datos.buscarCargo()
        centro = datos.buscarCentro()

        print("\n****************************************************")
        print(f"Bienvenid@ {cargo[1]}")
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
        3. Autoevaluaciones
        4. Subir evidencias
        5. Asignar evaluador
        6. Calificar evidencias
        7. Ver resultados
        8. Salir
        """)

        accion = input("Digita el numero de la opcion: ")
        hazEl = registros_calificados.acciones.Acciones()

        if accion == "1":
            # programa del centro y como va, elegido[0] es el programa y elegido[1] su centro
            elegido = hazEl.elegirProgramaCentro(usuario)
            if elegido != None:
                hazEl.consultar(elegido[0], elegido[1])
            self.menuAseguramiento(usuario)
        elif accion == "2":
            hazEl.registrar(usuario)
            self.menuAseguramiento(usuario)
        elif accion == "3":
            # elige el programa, muestra su informacion y abre la autoevaluacion 1 o la 2
            autoevaluacion = autoevaluaciones.acciones.Acciones().abrir(usuario)
            if autoevaluacion != None:
                evidencias.acciones.Acciones().condiciones(usuario, autoevaluacion)
            self.menuAseguramiento(usuario)
        elif accion == "4":
            # sigue subiendo evidencias a una autoevaluacion ya abierta
            print(f"\nOk {usuario[1]}!! Vamos a subir evidencias...")
            autoevaluacion = autoevaluaciones.acciones.Acciones().elegir(usuario)
            if autoevaluacion != None:
                evidencias.acciones.Acciones().condiciones(usuario, autoevaluacion)
            self.menuAseguramiento(usuario)
        elif accion == "5":
            evaluacion = evaluaciones.acciones.Acciones()
            evaluacion.asignar(usuario)
            self.menuAseguramiento(usuario)
        elif accion == "6":
            # aseguramiento tambien califica las evidencias donde es uno de los 4 cargos
            evaluaciones.acciones.Acciones().evaluar(usuario)
            self.menuAseguramiento(usuario)
        elif accion == "7":
            # programas del centro, sus autoevaluaciones y los promedios
            evaluaciones.acciones.Acciones().resultados(usuario)
            self.menuAseguramiento(usuario)
        elif accion == "8":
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
