# Fecha y hora actual.

from datetime import datetime

fecha_hora_actual = datetime.now()

print("Fecha actual y hora: ")
print(fecha_hora_actual)
print(f"Anio: {fecha_hora_actual.year}")
print(f"Mes: {fecha_hora_actual.month}")
print(f"Dia: {fecha_hora_actual.day}")
print(f"Hora: {fecha_hora_actual.hour}")
print(f"Minutos: {fecha_hora_actual.minute}")
print(f"Segundos: {fecha_hora_actual.second}")

print(f"Formato legible: {fecha_hora_actual.strftime('%Y-%m-%d %H:%M:%S')}")