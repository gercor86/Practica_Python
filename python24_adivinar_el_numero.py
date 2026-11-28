# Adivina el numero.
import random

def adivina_numero():
    numero_secreto = random.randint(1, 100)
    intentos = 0
    print("¡Bienvenido al juego adivina el número!")
    print("Estoy pensando en un número del 1 al 100 .")
    
    while True:
        try:
            intento = int(input("Ingresa tu suposición: "))
            intentos += 1
            
            if intento < numero_secreto:
                print("Demasiado bajo. Elige otro número.")
            
            elif intento > numero_secreto:
                print("Demasiado alto. Elige otro número.")
            
            else:
                print(f"¡Felicidades! Acertaste el número {numero_secreto} en {intentos} intentos.")
                break
        except ValueError:
            print("Entrada invalida. Por favor, ingresa un número entero.")
            
adivina_numero()