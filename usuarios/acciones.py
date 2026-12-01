import usuarios.usuario as modelo

class Acciones:

    def registro(self):
        print("\nOk!! Vamos a registrarte en el sistema...")

        nombre = input("¿Cual es tu nombre?: ")
        apellidos = input("¿Cuales son tus apellidos?: ")
        email = input("Digita tu email: ")
        password = input("Digita tu contraseña: ")

        lista = modelo.Usuario()

        # Elegir el rol
        print("\n---------- ROLES ----------")
        roles = lista.listarRoles()
        for rol in roles:
            print(f"{rol[0]}. {rol[1]}")
        rol_id = input("Digita el numero de tu rol: ")

        # Solo el evaluador tiene cargo
        cargo_id = None
        if rol_id == "2":
            print("\n---------- CARGOS ----------")
            cargos = lista.listarCargos()
            for cargo in cargos:
                print(f"{cargo[0]}. {cargo[1]}")
            cargo_id = input("Digita el numero de tu cargo: ")

        # Elegir el centro de formacion
        print("\n---------- CENTROS ----------")
        centros = lista.listarCentros()
        for centro in centros:
            print(f"{centro[0]}. {centro[1]} - {centro[2]}")
        centro_id = input("Digita el numero de tu centro: ")

        usuario = modelo.Usuario(nombre, apellidos, email, password, rol_id, cargo_id, centro_id)
        registro = usuario.registrar()

        if registro[0] >= 1:
            print(f"\nPerfecto {registro[1].nombre}, te has registrado con el email {registro[1].email}")
        else:
            print("\nNo te has registrado correctamente!!")
