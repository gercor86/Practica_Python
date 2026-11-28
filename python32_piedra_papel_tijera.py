# Piedra papel y tijera.

import random

def jugar_piedra_papel_tijera():
    opciones = ["piedra", "papel", "tijera"]
    
    print("\n--- ¡Juego de Piedra, Papel o Tijera! ---")
    print("Elige una opción: piedra, papel o tijera")

    while True:
        eleccion_usuario = input("Tu elección: ").lower()
        if eleccion_usuario in opciones:
            break
        else:
            print("Opción inválida. Por favor, elige 'piedra', 'papel' o 'tijera'.")

    eleccion_computadora = random.choice(opciones)

    print(f"Tú elegiste: {eleccion_usuario}")
    print(f"La computadora eligió: {eleccion_computadora}")

    if eleccion_usuario == eleccion_computadora:
        print("¡Es un empate!")
    elif (eleccion_usuario == "piedra" and eleccion_computadora == "tijera") or \
         (eleccion_usuario == "papel" and eleccion_computadora == "piedra") or \
         (eleccion_usuario == "tijera" and eleccion_computadora == "papel"):
        print("¡Ganaste!")
    else:
        print("¡Perdiste!")

jugar_piedra_papel_tijera()