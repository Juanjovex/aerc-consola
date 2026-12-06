import datetime
import registros_calificados.registro_calificado as modelo

class Acciones:

    # elegir programa
    def elegirPrograma(self):
        lista = modelo.RegistroCalificado()
        programas = lista.listarProgramas()

        print("\n---------- PROGRAMAS ----------")
        for programa in programas:
            print(f"{programa[0]}. {programa[1]}")

        programa_id = input("Digita el numero del programa: ")

        elegido = modelo.RegistroCalificado(programa_id)
        programa = elegido.buscarPrograma()

        if programa == None:
            print("\nEse programa no existe!!")

        return programa

    # elegir un programa del centro del usuario, usuario[7] es su centro
    def elegirProgramaCentro(self, usuario):
        lista = modelo.RegistroCalificado(centro_id = usuario[7])
        programas = lista.listarProgramasCentro()

        if len(programas) == 0:
            print("\nTu centro no tiene programas, registra una resolucion con la opcion 2")
            return None

        print("\n---------- PROGRAMAS DE TU CENTRO ----------")
        numeros = []
        for programa in programas:
            print(f"{programa[0]}. {programa[1]}")
            numeros.append(str(programa[0]))

        programa_id = input("Digita el numero del programa: ")

        if programa_id not in numeros:
            print("\nEse programa no esta en la lista!!")
            return None

        elegido = modelo.RegistroCalificado(programa_id, usuario[7])
        programa = elegido.buscarPrograma()
        programa_centro = elegido.buscarProgramaCentro()

        # se devuelve el programa y su relacion con el centro
        return [programa, programa_centro]

    # registrar la resolucion de registro calificado de un programa en el centro del usuario
    def registrar(self, usuario):
        print(f"\nOk {usuario[1]}!! Vamos a registrar la resolucion de registro calificado...")

        programa = self.elegirPrograma()

        if programa != None:
            # el centro es el del aseguramiento de la calidad, usuario[7]
            datos = modelo.RegistroCalificado(programa[0], usuario[7])
            centro = datos.buscarCentro()

            numero = input("Digita el numero de la resolucion: ")

            if numero == "":
                print("\nDebes digitar el numero de la resolucion!!")
                return None

            # la fecha de inicio del registro calificado se digita
            texto = input("Digita la fecha de inicio del registro calificado (AAAA-MM-DD): ")

            # si la fecha no tiene ese formato sale error
            try:
                fecha_inicio = datetime.datetime.strptime(texto, "%Y-%m-%d")
            except:
                print("\nEsa fecha no es valida, debe ser asi: 2026-12-04")
                return None

            if fecha_inicio > datetime.datetime.now():
                print("\nLa fecha no puede ser despues de hoy!!")
                return None

            # simulacion: el documento sale del numero de la resolucion
            tecla = input("Presiona x para subir el documento de la resolucion: ")

            if tecla != "x" and tecla != "X":
                print("\nNo se subio el documento, la resolucion no se guardo!!")
                return None

            documento = f"{numero}.pdf"

            # si el centro no tiene el programa se agrega
            programa_centro = datos.buscarProgramaCentro()

            if programa_centro == None:
                programa_centro_id = datos.agregarProgramaCentro()
            else:
                programa_centro_id = programa_centro[0]

            # usuario[0] es quien registra la resolucion
            registro = modelo.RegistroCalificado(programa[0], usuario[7], numero, programa_centro_id, documento, usuario[0], fecha_inicio)
            guardar = registro.guardar()

            if guardar[0] >= 1:
                # traer las fechas que calculo la base de datos
                fechas = registro.buscar()

                print(f"\nPerfecto!! Se guardo la resolucion {numero}")
                print(f"Programa: {programa[1]}")
                print(f"Centro: {centro[1]} - {centro[2]}")
                print(f"Documento: {documento}")
                print("\n----- Fechas del registro calificado -----")
                print(f"Fecha de inicio: {fechas[4].strftime('%Y-%m-%d')}")
                print(f"Autoevaluacion 1: {fechas[6].strftime('%Y-%m-%d')}")
                print(f"Autoevaluacion 2: {fechas[7].strftime('%Y-%m-%d')}")
                print(f"Fecha limite de renovacion: {fechas[8].strftime('%Y-%m-%d')}")
                print(f"Vence: {fechas[5].strftime('%Y-%m-%d')}")
            else:
                print("\nNo se guardo, puede que esa resolucion ya exista!!")

    # consultar como va el programa en el centro
    def consultar(self, programa, programa_centro):
        datos = modelo.RegistroCalificado(programa[0], programa_centro_id = programa_centro[0])
        registros = datos.listar()

        print("\n=============== ESTADO DEL PROGRAMA ===============")
        print(f"Programa: {programa[1]}")
        print(f"Centro: {programa_centro[1]}")
        print(f"Regional: {programa_centro[2]}")

        if len(registros) == 0:
            print("No tiene registro calificado en este centro")
            print("===================================================")
            return None

        # registro[3] es cuando vence, del 4 al 7 son las fechas de las alertas
        registro = registros[0]
        hoy = datetime.date.today()
        autoevaluaciones = datos.listarAutoevaluaciones(registro[0])

        print("\n----- Registro calificado -----")
        print(f"Resolucion: {registro[1]}")
        print(f"Fecha de inicio: {registro[2].date()}")
        print(f"Vence: {registro[3].date()}")

        print("\n----- Fechas -----")
        print(f"Autoevaluacion 1: {registro[4].date()}")
        print(f"Autoevaluacion 2: {registro[5].date()}")
        print(f"Fecha limite de renovacion: {registro[7].date()}")

        # alerta segun las fechas (.date() deja solo el dia, sin la hora)
        if hoy > registro[3].date():
            print("\nEstado: VENCIDO, hay que presentar un registro calificado nuevo")
        elif hoy > registro[7].date():
            print("\nEstado: SE PASO LA FECHA para pedir la renovacion, hay que presentar un registro nuevo")
        elif hoy >= registro[6].date():
            print(f"\nEstado: ALERTA!! Hay que pedir la renovacion hasta el {registro[7].date()}")
        elif hoy >= registro[5].date() and len(autoevaluaciones) < 2:
            print("\nEstado: ALERTA!! Ya toca hacer la autoevaluacion 2")
        elif hoy >= registro[4].date() and len(autoevaluaciones) < 1:
            print("\nEstado: ALERTA!! Ya toca hacer la autoevaluacion 1")
        else:
            print("\nEstado: VIGENTE")

        # autoevaluaciones del registro
        terminadas = 0

        print(f"\n----- Autoevaluaciones: {len(autoevaluaciones)} de 2 -----")

        for autoevaluacion in autoevaluaciones:
            cuenta = datos.contarAutoevaluacion(autoevaluacion[0])

            # cuenta: evidencias, pendientes, evaluadas
            if cuenta[0] == 0:
                estado = "Sin evidencias"
            elif cuenta[1] > 0 or cuenta[2] == 0:
                estado = "En proceso"
            else:
                estado = "Terminada"
                terminadas += 1

            print(f"Autoevaluacion {autoevaluacion[4]} - abierta el {autoevaluacion[3]} - {estado} ({cuenta[0]} evidencias, {cuenta[1]} evaluaciones pendientes)")

        # para renovar se necesitan las 2 terminadas
        if terminadas >= 2:
            print("Ya tiene las 2 autoevaluaciones terminadas para pedir la renovacion")
        else:
            print(f"Para pedir la renovacion faltan {2 - terminadas} autoevaluaciones terminadas")

        # resoluciones anteriores
        if len(registros) > 1:
            print("\n----- Resoluciones anteriores -----")
            for anterior in registros[1:]:
                print(f"{anterior[1]} - del {anterior[2]} al {anterior[3]}")

        print("===================================================")
