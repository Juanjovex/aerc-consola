"""
Proyecto Registro Calificado con Python y MySql por Consola
- Abrir un asistente
- Si elegimos registro, creara un usuario en la base de datos
"""
from usuarios import acciones

print("""
Acciones disponibles:
    - registro
""")

hazEl = acciones.Acciones()

accion = input("¿Que quieres hacer?: ")

if accion == "registro":
    hazEl.registro()
else:
    print("\nEsa accion no existe!!")
