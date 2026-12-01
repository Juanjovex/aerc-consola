import datetime

def fechaHoy():
    dias = ["Domingo", "Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado"]
    meses = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]

    fecha = datetime.datetime.now()

    # %w es el numero del dia de la semana (0 es domingo)
    dia = dias[int(fecha.strftime("%w"))]
    mes = meses[fecha.month - 1]

    return f"{dia} {fecha.day} {mes} {fecha.year}"
