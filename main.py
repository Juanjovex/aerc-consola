from usuarios import acciones

hazEl = acciones.Acciones()
accion = ""

# el menu de inicio se repite hasta que elija salir
while accion != "3":
    print("\n========= REGISTRO CALIFICADO =========")

    print("""
    1. Registrame
    2. Iniciar sesion
    3. Salir
    """)

    accion = input("Digita el numero de la opcion: ")

    if accion == "1":
        hazEl.registro()
    elif accion == "2":
        hazEl.login()
    elif accion == "3":
        print("\nHasta pronto!!")
    else:
        print("\nEsa accion no existe!!")
