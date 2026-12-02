import datetime
import registros_calificados.registro_calificado as modelo

class Acciones:

    # Pide una parte del nombre, muestra los programas y devuelve el elegido
    def elegirPrograma(self):
        texto = input("\nEscribe el nombre del programa (o deja vacio para ver todos): ")

        lista = modelo.RegistroCalificado()
        programas = lista.buscarProgramas(texto)

        if len(programas) == 0:
            print("\nNo hay programas con ese nombre!!")
            return None

        print("\n---------- PROGRAMAS ----------")
        for programa in programas:
            print(f"{programa[0]}. {programa[1]}")

        programa_id = input("Digita el numero del programa: ")

        elegido = modelo.RegistroCalificado(programa_id)
        programa = elegido.buscarPrograma()

        if programa == None:
            print("\nEse programa no existe!!")

        return programa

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
            registro = modelo.RegistroCalificado(programa[0], usuario[8], numero, fecha_inicio)
            guardar = registro.guardar()

            if guardar[0] >= 1:
                print(f"\nPerfecto!! Se guardo el registro {numero} para {programa[1]}")
                print("Vence 7 años despues del inicio")
            else:
                print("\nNo se guardo el registro, puede que ese numero ya exista!!")

    # Muestra los registros calificados del programa en el centro del usuario
    def consultar(self, usuario, programa):
        registro = modelo.RegistroCalificado(programa[0], usuario[8])
        registros = registro.listar()

        if len(registros) == 0:
            print(f"\n{programa[1]} no tiene registro calificado en tu centro")
        else:
            print(f"\nRegistros calificados de {programa[1]}:")

            # registro: 0=id, 1=programa_id, 2=centro_id, 3=numero, 4=fecha_inicio, 5=fecha_fin
            for registro in registros:
                print("\n************************************")
                print(f"Numero: {registro[3]}")
                print(f"Inicio: {registro[4]}")
                print(f"Vence: {registro[5]}")
                print("************************************")
