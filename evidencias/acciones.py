import evidencias.evidencia as modelo
import evaluaciones.acciones

class Acciones:

    # muestra las 9 condiciones de la autoevaluacion y entra a la que elija
    def condiciones(self, usuario, autoevaluacion):
        lista = modelo.Evidencia()
        condiciones = lista.listarCondiciones()

        # autoevaluacion[4] es el numero (1 o 2)
        print(f"\n---------- CONDICIONES - AUTOEVALUACION {autoevaluacion[4]} ----------")
        for condicion in condiciones:
            print(f"{condicion[0]}. {condicion[1]}")
        print("0. Terminar")

        condicion_id = input("Digita el numero de la condicion: ")

        if condicion_id == "0":
            print("\nVolviendo al menu principal...")
            return None

        elegida = modelo.Evidencia(condicion_id = condicion_id)
        condicion = elegida.buscarCondicion()

        if condicion == None:
            print("\nEsa condicion no existe!!")
        else:
            self.items(usuario, autoevaluacion, condicion)

        # vuelve a mostrar las condiciones hasta que elija 0
        self.condiciones(usuario, autoevaluacion)

    # muestra los items de la condicion y sube la evidencia al que elija
    def items(self, usuario, autoevaluacion, condicion):
        lista = modelo.Evidencia(autoevaluacion[0], condicion_id = condicion[0])
        items = lista.listarItems()

        # codigos de los items que ya tienen evidencia en esta autoevaluacion
        subidas = []
        for evidencia in lista.listar():
            subidas.append(evidencia[1])

        print(f"\n---------- ITEMS - {condicion[1]} ----------")
        numeros = []
        for item in items:
            if item[1] in subidas:
                estado = " (ya tiene evidencia)"
            else:
                estado = ""
            print(f"{item[0]}. {item[1]}{estado}")
            numeros.append(str(item[0]))
        print("0. Volver a las condiciones")

        item_id = input("Digita el numero del item: ")

        if item_id == "0":
            return None

        if item_id not in numeros:
            print("\nEse item no es de esta condicion!!")
        else:
            elegido = modelo.Evidencia(item_id = item_id)
            item = elegido.buscarItem()
            self.subir(usuario, autoevaluacion, item)

        # vuelve a mostrar los items hasta que elija 0
        self.items(usuario, autoevaluacion, condicion)

    # simula que sube la evidencia del item y despues asigna los evaluadores
    def subir(self, usuario, autoevaluacion, item):
        # item[2] es el codigo y item[3] lo que debe tener
        print(f"\nItem {item[2]}: {item[3]}")

        tecla = input("\nPresiona x para subir la evidencia: ")

        if tecla != "x" and tecla != "X":
            print("\nNo se subio la evidencia")
            return None

        # simulacion: el nombre y el archivo salen del codigo del item
        nombre = f"Evidencia {item[2]}"
        archivo = f"evidencia_{item[2]}.pdf"

        # usuario[0] es quien la sube
        evidencia = modelo.Evidencia(autoevaluacion[0], item[0], nombre, archivo, usuario[0])
        guardar = evidencia.guardar()

        if guardar[0] >= 1:
            print(f"\nPerfecto!! Se subio el archivo {archivo}")

            # guardar[1].id es el id de la evidencia que se acaba de subir
            print("\nAhora asigna quien va a evaluar esta evidencia")
            asignar = evaluaciones.acciones.Acciones()
            asignar.asignarEvidencia(usuario, str(guardar[1].id))
        else:
            print("\nNo se subio, este item ya tiene evidencia en esta autoevaluacion!!")
