import autoevaluaciones.acciones
import evidencias.evidencia as evidencia_modelo
import evaluaciones.evaluacion as modelo

class Acciones:

    # asignar evaluadores a una evidencia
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

        self.asignarEvidencia(usuario, evidencia_id)

    # asignar evaluadores a una evidencia que ya se eligio
    def asignarEvidencia(self, usuario, evidencia_id):
        datos = modelo.Evaluacion(evidencia_id)

        # los que ya estan asignados, asignado[4] es su puesto
        asignados = datos.listarAsignados()
        ocupados = []
        if len(asignados) > 0:
            print("\n---------- YA ASIGNADOS ----------")
            for asignado in asignados:
                if asignado[3] != None:
                    estado = f"califico {asignado[3]}"
                else:
                    estado = "pendiente"

                if asignado[4] == 1:
                    puesto = "1 (responsable)"
                else:
                    puesto = str(asignado[4])

                print(f"Evaluador {puesto}: {asignado[0]} {asignado[1]} - {asignado[2]} - {estado}")
                ocupados.append(asignado[4])

        # cada evidencia lleva 4 evaluadores
        if len(ocupados) == 4:
            print("\nEsta evidencia ya tiene sus 4 evaluadores!!")
            return None

        # solo salen los del centro con los cargos del item
        evaluadores = datos.listarEvaluadores()

        if len(evaluadores) == 0:
            print("\nNo hay evaluadores en el centro con los cargos de este item")
            print("Registra uno con la opcion 1 del inicio (rol Evaluador) o asignalo despues con la opcion 5")
            return None

        print("\n---------- EVALUADORES ----------")
        numeros = []
        for evaluador in evaluadores:
            print(f"{evaluador[0]}. {evaluador[1]} {evaluador[2]} - {evaluador[3]}")
            numeros.append(str(evaluador[0]))

        # se llenan los puestos libres del 1 al 4, el 1 es el responsable
        orden = 1
        evaluador_id = ""

        while orden <= 4 and evaluador_id != "0":
            if orden in ocupados:
                orden += 1
            else:
                if orden == 1:
                    puesto = "Evaluador 1 (responsable)"
                else:
                    puesto = f"Evaluador {orden}"

                evaluador_id = input(f"{puesto}, digita su numero (0 para terminar): ")

                if evaluador_id in numeros:
                    asignacion = modelo.Evaluacion(evidencia_id, evaluador_id, usuario[0], orden = orden)
                    asignar = asignacion.asignar()

                    if asignar[0] >= 1:
                        print("Asignado!!")
                        orden += 1
                    else:
                        print("Esa persona ya estaba asignada a esta evidencia!!")
                elif evaluador_id != "0":
                    print("Ese evaluador no esta en la lista!!")

        # avisar si quedaron puestos sin llenar
        if orden <= 4:
            print("\nFaltan evaluadores, puedes completarlos despues con la opcion 5")
        else:
            print("\nPerfecto!! La evidencia quedo con sus 4 evaluadores")

    # evidencias pendientes del evaluador
    def pendientes(self, usuario):
        datos = modelo.Evaluacion(evaluador_id = usuario[0])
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

        datos = modelo.Evaluacion(evaluador_id = usuario[0], asignacion_id = asignacion_id)
        pendiente = datos.buscarPendiente()

        if pendiente == None:
            print("\nEsa evidencia no esta pendiente para ti!!")
            return None

        # pendiente[2] es lo que debe tener la evidencia
        print(f"\nItem {pendiente[1]}: {pendiente[2]}")
        print(f"Evidencia: {pendiente[3]}")
        print(f"Enlace: {pendiente[4]}")

        print("""
        ---------- ESCALA ----------
        Plenamente              4.50 a 5.00
        Alto grado              4.00 a 4.49
        Aceptablemente          3.50 a 3.99
        Insatisfactoriamente    3.00 a 3.49
        No se cumple            1.00 a 2.99
        """)

        nota = input("Digita la nota de 1 a 5: ")

        try:
            nota = float(nota)
        except:
            print("\nLa nota debe ser un numero!! Ejemplo: 4.5")
            return None

        if nota < 1 or nota > 5:
            print("\nLa nota debe estar entre 1 y 5!!")
            return None

        observacion = input("Digita una observacion: ")

        evaluacion = modelo.Evaluacion(asignacion_id = asignacion_id, nota = nota, observacion = observacion)
        guardar = evaluacion.guardar()

        if guardar[0] >= 1:
            print(f"\nPerfecto!! Calificaste el item {pendiente[1]} con {nota} - {self.grado(nota)}")
        else:
            print("\nNo se guardo la calificacion!!")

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
