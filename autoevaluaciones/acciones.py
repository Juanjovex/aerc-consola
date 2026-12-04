import datetime
import registros_calificados.acciones
import registros_calificados.registro_calificado as registro_modelo
import autoevaluaciones.autoevaluacion as modelo

class Acciones:

    # elegir la autoevaluacion de un programa del centro del usuario
    def elegir(self, usuario):
        registros = registros_calificados.acciones.Acciones()
        elegido = registros.elegirProgramaCentro(usuario)

        if elegido == None:
            return None

        # elegido[0] es el programa y elegido[1] su relacion con el centro
        programa = elegido[0]
        programa_centro = elegido[1]

        datos = registro_modelo.RegistroCalificado(programa[0], programa_centro_id = programa_centro[0])
        lista = datos.listar()

        if len(lista) == 0:
            print("\nEste programa no tiene registro calificado en este centro")
            return None

        numero = input("Digita el numero de la autoevaluacion (1 o 2): ")

        # lista[0] es el registro mas nuevo
        elegida = modelo.Autoevaluacion(lista[0][0], numero = numero)
        autoevaluacion = elegida.buscar()

        if autoevaluacion == None:
            print(f"\nLa autoevaluacion {numero} no esta abierta, abrela con la opcion 3")

        return autoevaluacion

    # abrir autoevaluacion 1 o 2
    def abrir(self, usuario):
        print(f"\nOk {usuario[1]}!! Vamos a abrir una autoevaluacion...")

        registros = registros_calificados.acciones.Acciones()
        elegido = registros.elegirProgramaCentro(usuario)

        if elegido != None:
            # elegido[0] es el programa y elegido[1] su relacion con el centro
            programa = elegido[0]
            programa_centro = elegido[1]

            if programa_centro != None:
                registros.consultar(programa, programa_centro)

                datos = registro_modelo.RegistroCalificado(programa[0], programa_centro_id = programa_centro[0])
                lista = datos.listar()

                if len(lista) == 0:
                    print("\nPrimero registra la resolucion de registro calificado (opcion 2)")
                    return None

                # se usa el registro mas nuevo, registro[3] es cuando vence
                registro = lista[0]

                if datetime.datetime.now() > registro[3]:
                    print("\nEl registro calificado esta vencido, no se puede abrir una autoevaluacion")
                    return None

                numero = input("\nDigita el numero de la autoevaluacion que vas a abrir (1 o 2): ")

                if numero != "1" and numero != "2":
                    print("\nSolo existe la autoevaluacion 1 y la 2!!")
                    return None

                autoevaluacion = modelo.Autoevaluacion(registro[0], usuario[0], numero)
                guardar = autoevaluacion.guardar()

                if guardar[0] >= 1:
                    print(f"\nPerfecto!! Se abrio la autoevaluacion {numero}")
                    print(f"Programa: {programa[1]}")
                    print(f"Centro: {programa_centro[1]}")
                    print(f"Resolucion: {registro[1]}")
                    print(f"Fecha: {guardar[1].fecha.strftime('%Y-%m-%d %H:%M')}")

                    # se devuelve la autoevaluacion para mostrar sus condiciones
                    return autoevaluacion.buscar()
                else:
                    print(f"\nNo se abrio, la autoevaluacion {numero} de este registro calificado ya existe!!")
