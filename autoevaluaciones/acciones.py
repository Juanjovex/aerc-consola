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

        return self.elegirDelPrograma(elegido)

    # elegir la autoevaluacion del programa que ya se eligio
    def elegirDelPrograma(self, elegido):
        # elegido[0] es el programa y elegido[1] su relacion con el centro
        programa = elegido[0]
        programa_centro = elegido[1]

        datos = registro_modelo.RegistroCalificado(programa[0], programa_centro_id = programa_centro[0])
        lista = datos.listar()

        if len(lista) == 0:
            print("\nEste programa no tiene registro calificado en este centro")
            return None

        # lista[0] es el registro mas nuevo
        autoevaluaciones = datos.listarAutoevaluaciones(lista[0][0])

        # si no hay ninguna no hay donde subir evidencias
        if len(autoevaluaciones) == 0:
            print("\nEste programa no tiene autoevaluaciones, abrela con la opcion 3")
            return None

        # si solo hay una se usa esa, si hay dos se elige
        if len(autoevaluaciones) == 1:
            return autoevaluaciones[0]

        numero = input("Digita el numero de la autoevaluacion (1 o 2): ")

        # la 1 es la primera que se abrio y la 2 la segunda
        if numero == "1":
            return autoevaluaciones[0]
        elif numero == "2":
            return autoevaluaciones[1]
        else:
            print("\nSolo existe la autoevaluacion 1 y la 2!!")
            return None

    # abrir la autoevaluacion, el numero 1 o 2 sale solo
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

                # si no tiene ninguna es la 1, si ya tiene la 1 es la 2
                autoevaluaciones = datos.listarAutoevaluaciones(registro[0])

                if len(autoevaluaciones) >= 2:
                    print("\nEste registro calificado ya tiene sus 2 autoevaluaciones, sube evidencias con la opcion 4")
                    return None

                numero = str(len(autoevaluaciones) + 1)

                autoevaluacion = modelo.Autoevaluacion(registro[0], usuario[0])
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
                    print(f"\nNo se abrio la autoevaluacion {numero}!!")
