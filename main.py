"""
Proyecto Registro Calificado con Python y MySql por Consola
- Abrir un asistente
- Si elegimos registro, creara un usuario en la base de datos
- Si elegimos login, identifica al usuario y le muestra su menu
"""
from usuarios import acciones

print("\nRegistro calificado con python y mysql por consola")

print("""
Acciones disponibles:
    - registro
    - login
""")

hazEl = acciones.Acciones()

accion = input("¿Que quieres hacer?: ")

if accion == "registro":
    hazEl.registro()
elif accion == "login":
    hazEl.login()
else:
    print("\nEsa accion no existe!!")
