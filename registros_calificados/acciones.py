import datetime
import registros_calificados.registro_calificado as modelo

class Acciones:

    # Muestra todos los programas con su numero y devuelve el elegido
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

    # Muestra los centros que dictan el programa y devuelve el elegido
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

    # Agrega un registro calificado a un programa del centro del usuario
    def agregar(self, usuario):
        print(f"\nOk {usuario[1]}!! Vamos a agregar un registro calificado...")

        programa = self.elegirPrograma()

        if programa != None:
            numero = input("Digita el numero del registro calificado: ")
            fecha_inicio = input("Digita la fecha de inicio (AAAA-MM-DD): ")

            # Comprobar que la fecha sea valida
            try:
                datetime.datetime.strptime(fecha_inicio, "%Y-%m-%d")
            except:
                print("\nLa fecha no es valida!! Debe ser asi: 2021-05-10")
                return None

            # usuario[8] es el centro del usuario
            centro = modelo.RegistroCalificado(programa[0], usuario[8])
            programa_centro = centro.buscarProgramaCentro()

            if programa_centro == None:
                programa_centro_id = centro.agregarProgramaCentro()
            else:
                programa_centro_id = programa_centro[0]

            registro = modelo.RegistroCalificado(programa[0], usuario[8], numero, fecha_inicio, programa_centro_id)
            guardar = registro.guardar()

            if guardar[0] >= 1:
                print(f"\nPerfecto!! Se guardo el registro {numero} para {programa[1]}")
                print("Vence 7 años despues del inicio")
            else:
                print("\nNo se guardo el registro, puede que ese numero ya exista!!")

    # Muestra como esta el programa en el centro elegido:
    # su registro calificado, si necesita renovacion y sus autoevaluaciones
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

        # registro: 0=id, 1=numero, 2=inicio, 3=vence, 4=limite para renovar, 5=desde cuando avisar
        registro = registros[0]
        hoy = datetime.date.today()

        print("\n----- Registro calificado -----")
        print(f"Numero: {registro[1]}")
        print(f"Inicio: {registro[2]}")
        print(f"Vence: {registro[3]}")
        print(f"Fecha limite para pedir renovacion: {registro[4]}")

        # Renovacion: se pide hasta 6 años menos 1 dia; se avisa año y medio antes de vencer
        if hoy > registro[3]:
            print("Estado: VENCIDO, hay que presentar un registro calificado nuevo")
        elif hoy > registro[4]:
            print("Estado: SE PASO LA FECHA para renovar, hay que presentar un registro nuevo")
        elif hoy >= registro[5]:
            print(f"Estado: ALERTA!! Hay que pedir la renovacion antes del {registro[4]}")
        else:
            print(f"Estado: VIGENTE, todavia no necesita renovacion (avisa desde el {registro[5]})")

        # Autoevaluaciones del registro
        autoevaluaciones = datos.listarAutoevaluaciones(registro[0])
        terminadas = 0

        print(f"\n----- Autoevaluaciones: {len(autoevaluaciones)} de 2 -----")

        # autoevaluacion: 0=id, 1=registro_id, 2=usuario_id, 3=fecha
        for autoevaluacion in autoevaluaciones:
            cuenta = datos.contarAutoevaluacion(autoevaluacion[0])

            # cuenta: 0=evidencias, 1=evaluaciones pendientes, 2=evaluaciones hechas
            if cuenta[0] == 0:
                estado = "Sin evidencias"
            elif cuenta[1] > 0 or cuenta[2] == 0:
                estado = "En proceso"
            else:
                estado = "Terminada"
                terminadas += 1

            print(f"{autoevaluaciones.index(autoevaluacion)+1}. {autoevaluacion[3]} - {estado} ({cuenta[0]} evidencias, {cuenta[1]} evaluaciones pendientes)")

        # Para renovar se necesitan las 2 autoevaluaciones terminadas
        if terminadas >= 2:
            print("Ya tiene las 2 autoevaluaciones terminadas para pedir la renovacion")
        else:
            print(f"Para pedir la renovacion faltan {2 - terminadas} autoevaluaciones terminadas")

        if len(registros) > 1:
            print(f"\nRegistros anteriores de este programa: {len(registros) - 1}")

        print("===================================================")
