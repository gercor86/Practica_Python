# temporizador
import time

def temporizador_cuenta_atras(segundos):
    while segundos > 0:
        minutos, segs = divmod(segundos, 60)
        horas, minutos = divmod(minutos, 60)
        formato_tiempo = f"{int(horas):02d}:{int(minutos):02d}:{int(segs):02d}"
        print(formato_tiempo, end='\r') # \r vuelve al inicio de la línea
        time.sleep(1) # Pausa por 1 segundo
        segundos -= 1
    print("¡Tiempo terminado!             ") 

try:
    duracion = int(input("Ingresa la duración del temporizador en segundos: "))
    if duracion <= 0:
        print("Por favor, ingresa un número positivo de segundos.")
    else:
        temporizador_cuenta_atras(duracion)
except ValueError:
    print("Entrada inválida. Por favor, ingresa un número entero.")