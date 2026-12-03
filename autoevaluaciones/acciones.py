import datetime
import registros_calificados.acciones
import registros_calificados.registro_calificado as registro_modelo
import autoevaluaciones.autoevaluacion as modelo

class Acciones:

    # Se elige el programa y el centro, se muestra como va y se abre la autoevaluacion 1 o 2
    def abrir(self, usuario):
        print(f"\nOk {usuario[1]}!! Vamos a abrir una autoevaluacion...")

        registros = registros_calificados.acciones.Acciones()
        programa = registros.elegirPrograma()

        if programa != None:
            programa_centro = registros.elegirCentro(programa)

            if programa_centro != None:
                registros.consultar(programa, programa_centro)

                datos = registro_modelo.RegistroCalificado(programa[0], programa_centro_id = programa_centro[0])
                lista = datos.listar()

                if len(lista) == 0:
                    print("\nPrimero registra la resolucion de registro calificado (opcion 2)")
                    return None

                # La autoevaluacion se le hace al registro calificado mas nuevo
                # registro: 0=id, 1=numero de la resolucion, 3=vence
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
                else:
                    print(f"\nNo se abrio, la autoevaluacion {numero} de este registro calificado ya existe!!")
