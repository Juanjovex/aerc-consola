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

    # elegir el centro que dicta el programa
    def elegirCentro(self, programa):
        lista = modelo.RegistroCalificado(programa[0])
        centros = lista.listarCentros()

        print("\n---------- CENTROS ----------")
        for centro in centros:
            print(f"{centro[0]}. {centro[1]} - {centro[2]}")

        centro_id = input("Digita el numero del centro: ")

        elegido = modelo.RegistroCalificado(programa[0], centro_id)
        programa_centro = elegido.buscarProgramaCentro()

        if programa_centro == None:
            print("\nEse centro no dicta este programa!!")

        return programa_centro

    # elegir centro de formacion
    def elegirCentroFormacion(self):
        lista = modelo.RegistroCalificado()
        centros = lista.listarCentrosFormacion()

        print("\n---------- CENTROS DE FORMACION ----------")
        for centro in centros:
            print(f"{centro[0]}. {centro[1]} - {centro[2]}")

        centro_id = input("Digita el numero del centro de formacion: ")

        elegido = modelo.RegistroCalificado(centro_id = centro_id)
        centro = elegido.buscarCentro()

        if centro == None:
            print("\nEse centro no existe!!")

        return centro

    # registrar la resolucion de registro calificado del programa en un centro
    def registrar(self, usuario):
        print(f"\nOk {usuario[1]}!! Vamos a registrar la resolucion de registro calificado...")

        programa = self.elegirPrograma()

        if programa != None:
            centro = self.elegirCentroFormacion()

            if centro != None:
                numero = input("Digita el numero de la resolucion: ")

                if numero == "":
                    print("\nDebes digitar el numero de la resolucion!!")
                    return None

                # si el centro no tiene el programa se agrega
                datos = modelo.RegistroCalificado(programa[0], centro[0])
                programa_centro = datos.buscarProgramaCentro()

                if programa_centro == None:
                    programa_centro_id = datos.agregarProgramaCentro()
                else:
                    programa_centro_id = programa_centro[0]

                registro = modelo.RegistroCalificado(programa[0], centro[0], numero, programa_centro_id)
                guardar = registro.guardar()

                if guardar[0] >= 1:
                    print(f"\nPerfecto!! Se guardo la resolucion {numero}")
                    print(f"Programa: {programa[1]}")
                    print(f"Centro: {centro[1]} - {centro[2]}")
                    print(f"Fecha de la resolucion: {guardar[1].fecha_inicio.strftime('%Y-%m-%d %H:%M')}")
                    print("El registro calificado dura 7 años desde esta fecha")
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
        print(f"Fecha de la resolucion: {registro[2].date()}")
        print(f"Vence: {registro[3].date()}")

        print("\n----- Fechas del registro calificado -----")
        print(f"Autoevaluacion 1 (a los 2 años y medio): {registro[4].date()}")
        print(f"Autoevaluacion 2 (a los 5 años): {registro[5].date()}")
        print(f"Aviso de renovacion (año y medio antes de vencer): {registro[6].date()}")
        print(f"Ultimo dia para pedir renovacion (6 años menos 1 dia): {registro[7].date()}")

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
