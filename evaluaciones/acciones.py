import autoevaluaciones.acciones
import registros_calificados.acciones
import evidencias.evidencia as evidencia_modelo
import evaluaciones.evaluacion as modelo

class Acciones:

    # asignar a las personas de los 4 cargos fijos de una evidencia
    def asignar(self, usuario):
        print(f"\nOk {usuario[1]}!! Vamos a asignar evaluadores...")

        autoevaluacion = autoevaluaciones.acciones.Acciones().elegir(usuario)

        if autoevaluacion == None:
            return None

        lista = evidencia_modelo.Evidencia(autoevaluacion[0])
        evidencias = lista.listar()

        if len(evidencias) == 0:
            print("\nEsta autoevaluacion no tiene evidencias, subelas con la opcion 4")
            return None

        print("\n---------- EVIDENCIAS ----------")
        numeros = []
        for evidencia in evidencias:
            print(f"{evidencia[0]}. Item {evidencia[1]} - {evidencia[2]}")
            numeros.append(str(evidencia[0]))

        evidencia_id = input("Digita el numero de la evidencia: ")

        if evidencia_id not in numeros:
            print("\nEsa evidencia no es de esta autoevaluacion!!")
            return None

        datos = modelo.Evaluacion(evidencia_id)
        asignados = datos.listarAsignados()
        asignadas = 0

        # se va por cada uno de los 4 cargos fijos, cargo[0] es el id y cargo[1] el nombre
        for cargo in datos.listarCargos():
            print(f"\n---------- CARGO: {cargo[1]} ----------")

            # los que ya estan asignados con este cargo, asignado[5] es su cargo
            for asignado in asignados:
                if asignado[5] == cargo[0]:
                    if asignado[4] != None:
                        estado = f"califico {asignado[4]}"
                    else:
                        estado = "pendiente"

                    print(f"Ya asignado: {asignado[0]} {asignado[1]} - lo asigno {asignado[3]} - {estado}")

            # aseguramiento (8) se asigna solo, hay uno por centro
            if cargo[0] == 8:
                propia = modelo.Evaluacion(evidencia_id, usuario[0], usuario[0])
                asignar = propia.asignar()

                if asignar[0] >= 1:
                    print("Te asignaste esta evidencia, calificala con la opcion 6")
                    asignadas += 1
            else:
                asignadas += self.asignarCargo(usuario, evidencia_id, cargo)

        print(f"\nPerfecto!! Asignaste {asignadas} personas a esta evidencia")

    # lista los usuarios del centro con ese cargo y los asigna hasta digitar 0
    def asignarCargo(self, usuario, evidencia_id, cargo):
        datos = modelo.Evaluacion(evidencia_id, cargo_id = cargo[0])
        evaluadores = datos.listarEvaluadores()

        if len(evaluadores) == 0:
            print("No hay mas usuarios del centro con este cargo para asignar")
            return 0

        numeros = []
        for evaluador in evaluadores:
            print(f"{evaluador[0]}. {evaluador[1]} {evaluador[2]}")
            numeros.append(str(evaluador[0]))

        evaluador_id = ""
        asignadas = 0

        while evaluador_id != "0":
            evaluador_id = input(f"Digita el numero del {cargo[1]} (0 para pasar al siguiente cargo): ")

            if evaluador_id in numeros:
                # usuario[0] es el aseguramiento que asigna
                asignacion = modelo.Evaluacion(evidencia_id, evaluador_id, usuario[0])
                asignar = asignacion.asignar()

                if asignar[0] >= 1:
                    print("Asignado!!")
                    asignadas += 1
                else:
                    print("Esa persona ya estaba asignada a esta evidencia!!")
            elif evaluador_id != "0":
                print("Esa persona no esta en la lista!!")

        return asignadas

    # aviso al iniciar sesion de las evidencias que tiene por evaluar
    def alerta(self, usuario):
        datos = modelo.Evaluacion(usuario_id = usuario[0])
        pendientes = datos.listarPendientes()

        if len(pendientes) > 0:
            print(f"\nALERTA!! Tienes {len(pendientes)} evidencias por evaluar")

    # evidencias pendientes del evaluador
    def pendientes(self, usuario):
        datos = modelo.Evaluacion(usuario_id = usuario[0])
        pendientes = datos.listarPendientes()

        if len(pendientes) == 0:
            print("\nNo tienes evidencias pendientes por evaluar")
            return pendientes

        print(f"\n---------- EVIDENCIAS PENDIENTES: {len(pendientes)} ----------")
        for pendiente in pendientes:
            print(f"{pendiente[0]}. Item {pendiente[1]} - {pendiente[4]} ({pendiente[2]} - {pendiente[3]})")

        return pendientes

    # calificar evidencia de 1 a 5
    def evaluar(self, usuario):
        pendientes = self.pendientes(usuario)

        if len(pendientes) == 0:
            return None

        asignacion_id = input("Digita el numero de la evidencia que vas a evaluar: ")

        datos = modelo.Evaluacion(usuario_id = usuario[0], asignacion_id = asignacion_id)
        pendiente = datos.buscarPendiente()

        if pendiente == None:
            print("\nEsa evidencia no esta pendiente para ti!!")
            return None

        # pendiente[2] es lo que debe tener la evidencia y pendiente[4] su documento
        print(f"\nItem {pendiente[1]}: {pendiente[2]}")
        print(f"Evidencia: {pendiente[3]}")
        print(f"Documento: {pendiente[4]}")

        print("""
        ---------- ESCALA ----------
        Plenamente              4.50 a 5.00
        Alto grado              4.00 a 4.49
        Aceptablemente          3.50 a 3.99
        Insatisfactoriamente    3.00 a 3.49
        No se cumple            1.00 a 2.99
        """)

        # si la nota no es valida vuelve a preguntar
        nota = ""
        while nota == "":
            texto = input("Digita la nota de 1 a 5: ")

            try:
                nota = float(texto)

                if nota < 1 or nota > 5:
                    print("La nota debe estar entre 1 y 5!! Intentalo otra vez")
                    nota = ""
            except:
                print("La nota debe ser un numero!! Ejemplo: 4.5")

        observacion = input("Digita una observacion: ")

        evaluacion = modelo.Evaluacion(asignacion_id = asignacion_id, nota = nota, observacion = observacion)
        guardar = evaluacion.guardar()

        if guardar[0] >= 1:
            print(f"\nPerfecto!! Calificaste el item {pendiente[1]} con {nota} - {self.grado(nota)}")
        else:
            print("\nNo se guardo la calificacion!!")

    # ver resultados de las autoevaluaciones de un programa del centro
    def resultados(self, usuario):
        print(f"\nOk {usuario[1]}!! Vamos a ver los resultados...")

        registros = registros_calificados.acciones.Acciones()
        elegido = registros.elegirProgramaCentro(usuario)

        if elegido == None:
            return None

        # muestra el registro y sus autoevaluaciones terminadas o en proceso
        registros.consultar(elegido[0], elegido[1])

        autoevaluacion = autoevaluaciones.acciones.Acciones().elegirDelPrograma(elegido)

        if autoevaluacion != None:
            self.resultadosAutoevaluacion(autoevaluacion)

    # evidencias de la autoevaluacion con su promedio, se repite hasta digitar 0
    def resultadosAutoevaluacion(self, autoevaluacion):
        lista = evidencia_modelo.Evidencia(autoevaluacion[0])
        evidencias = lista.listar()

        if len(evidencias) == 0:
            print("\nEsta autoevaluacion no tiene evidencias")
            return None

        # autoevaluacion[4] es el numero (1 o 2)
        print(f"\n---------- RESULTADOS - AUTOEVALUACION {autoevaluacion[4]} ----------")
        numeros = []

        # el resultado del item es el promedio de sus 4 cargos
        for evidencia in evidencias:
            resultado = self.resultado(evidencia[0])
            print(f"{evidencia[0]}. Item {evidencia[1]} - {resultado}")
            numeros.append(str(evidencia[0]))

        print("0. Volver al menu")
        evidencia_id = input("Digita el numero de la evidencia para ver sus calificaciones: ")

        if evidencia_id == "0":
            return None

        if evidencia_id not in numeros:
            print("\nEsa evidencia no esta en la lista!!")
        else:
            self.detalle(evidencia_id)

        self.resultadosAutoevaluacion(autoevaluacion)

    # asignaciones y calificaciones de una evidencia
    def detalle(self, evidencia_id):
        datos = modelo.Evaluacion(evidencia_id)

        print("\n---------- ASIGNACIONES Y CALIFICACIONES ----------")
        asignados = datos.listarAsignados()

        if len(asignados) == 0:
            print("Esta evidencia no tiene personas asignadas")

        for asignado in asignados:
            if asignado[4] != None:
                nota = f"califico {asignado[4]}"
            else:
                nota = "pendiente"

            print(f"{asignado[0]} {asignado[1]} - {asignado[2]} - lo asigno {asignado[3]} - {nota}")

        # cargo[1] es cuantas notas tiene y cargo[2] su promedio
        print("\n---------- PROMEDIO DE LOS 4 CARGOS ----------")
        for cargo in datos.listarPromedios():
            if cargo[2] == None:
                print(f"{cargo[0]}: sin calificar")
            else:
                print(f"{cargo[0]}: {round(cargo[2], 2)} ({cargo[1]} notas)")

        print(f"\nResultado del item: {self.resultado(evidencia_id)}")

    # resultado del item: el promedio de las notas de sus 4 cargos
    # solo sale cuando los 4 cargos ya calificaron
    def resultado(self, evidencia_id):
        datos = modelo.Evaluacion(evidencia_id)
        cargos = datos.listarPromedios()
        suma = 0
        calificaron = 0

        for cargo in cargos:
            if cargo[2] != None:
                suma += float(cargo[2])
                calificaron += 1

        if calificaron == 0:
            return "sin calificar"

        if calificaron < len(cargos):
            return f"en proceso ({calificaron} de {len(cargos)} cargos calificaron)"

        promedio = suma / calificaron
        return f"{round(promedio, 2)} - {self.grado(promedio)}"

    # grado segun la escala del excel
    def grado(self, nota):
        if nota <= 2.99:
            return "No se cumple"
        elif nota <= 3.49:
            return "Insatisfactoriamente"
        elif nota <= 3.99:
            return "Aceptablemente"
        elif nota <= 4.49:
            return "Alto grado"
        else:
            return "Plenamente"
