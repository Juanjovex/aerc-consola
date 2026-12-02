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

        # Revisar que el correo sea del SENA segun el cargo
        if self.validar_correo_sena(email, cargo_id) == False:
            print("\nEl correo no es valido para tu cargo!!")
            print("Aprendices: @soy.sena.edu.co")
            print("Egresados: @soy.sena.edu.co u otro correo")
            print("Instructores y administrativos: @sena.edu.co")
            return None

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
        -consultar programa (consultar)
        -agregar registro calificado (agregar)
        -abrir autoevaluacion (abrir)
        -subir evidencias (subir)
        -asignar evaluador (asignar)
        -ver resultados (resultados)
        -salir (salir)
        """)

        accion = input("¿Que quieres hacer?: ")
        hazEl = registros_calificados.acciones.Acciones()

        if accion == "consultar":
            # Primero se elige el programa y despues que se quiere ver de el
            programa = hazEl.elegirPrograma()
            if programa != None:
                self.menuPrograma(usuario, programa)
            self.menuAseguramiento(usuario)
        elif accion == "agregar":
            hazEl.agregar(usuario)
            self.menuAseguramiento(usuario)
        elif accion == "abrir":
            print("\nVamos a abrir una autoevaluacion...")
            self.menuAseguramiento(usuario)
        elif accion == "subir":
            print("\nVamos a subir una evidencia...")
            self.menuAseguramiento(usuario)
        elif accion == "asignar":
            print("\nVamos a asignar evaluadores...")
            self.menuAseguramiento(usuario)
        elif accion == "resultados":
            print("\nVamos a ver los resultados...")
            self.menuAseguramiento(usuario)
        elif accion == "salir":
            print(f"\nOk {usuario[1]}, hasta pronto!!!...")
            exit()
        else:
            print("\nEsa accion no existe!!")
            self.menuAseguramiento(usuario)

    # Menu que sale cuando se consulta un programa de formacion
    def menuPrograma(self, usuario, programa):
        print(f"""
        Consultar programa: {programa[1]}
        -ver registro calificado (registro)
        -ver autoevaluaciones y su estado (autoevaluaciones)
        -ver alerta de renovacion (renovacion)
        -volver al menu principal (volver)
        """)

        accion = input("¿Que quieres consultar?: ")
        hazEl = registros_calificados.acciones.Acciones()

        if accion == "registro":
            hazEl.consultar(usuario, programa)
            self.menuPrograma(usuario, programa)
        elif accion == "autoevaluaciones":
            print("\nVamos a ver las autoevaluaciones...")
            self.menuPrograma(usuario, programa)
        elif accion == "renovacion":
            print("\nVamos a ver si ya toca pedir la renovacion...")
            self.menuPrograma(usuario, programa)
        elif accion == "volver":
            print("\nVolviendo al menu principal...")
        else:
            print("\nEsa accion no existe!!")
            self.menuPrograma(usuario, programa)

    # Menu del rol evaluador
    def menuEvaluador(self, usuario):
        print("""
        Acciones disponibles:
        -ver evidencias pendientes (pendientes)
        -evaluar evidencia (evaluar)
        -salir (salir)
        """)

        accion = input("¿Que quieres hacer?: ")

        if accion == "pendientes":
            print("\nVamos a ver cuantas evidencias te faltan...")
            self.menuEvaluador(usuario)
        elif accion == "evaluar":
            print("\nVamos a evaluar una evidencia...")
            self.menuEvaluador(usuario)
        elif accion == "salir":
            print(f"\nOk {usuario[1]}, hasta pronto!!!...")
            exit()
        else:
            print("\nEsa accion no existe!!")
            self.menuEvaluador(usuario)

    # Revisa que el correo sea del SENA segun el cargo
    # cargo_id: "1" Aprendiz, "3" Egresado, los demas son instructores y administrativos
    def validar_correo_sena(self, correo, cargo_id):
        correo = correo.lower()

        # Aprendices: correo @soy.sena.edu.co
        if cargo_id == "1":
            return correo.endswith("@soy.sena.edu.co") and len(correo) > 16
        # Egresados: @soy.sena.edu.co o cualquier otro correo
        elif cargo_id == "3":
            return "@" in correo and "." in correo
        # Instructores, administrativos y aseguramiento: correo @sena.edu.co
        else:
            return correo.endswith("@sena.edu.co") and len(correo) > 12
