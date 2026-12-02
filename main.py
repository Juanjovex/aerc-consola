"""
Proyecto Registro Calificado con Python y MySql por Consola
- Abrir un asistente
- Si elegimos registro, creara un usuario en la base de datos
- Si elegimos login, identifica al usuario y le muestra su menu
"""
from usuarios import acciones

print("\n========= REGISTRO CALIFICADO =========")

print("""
    1. Registrame
    2. Iniciar sesion
""")

hazEl = acciones.Acciones()

accion = input("Digita el numero de la opcion: ")

if accion == "1":
    hazEl.registro()
elif accion == "2":
    hazEl.login()
else:
    print("\nEsa accion no existe!!")
