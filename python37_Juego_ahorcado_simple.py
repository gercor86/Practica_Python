# Juego del ahorcado simplificado.

import random

def juego_ahorcado_simplificado():
    palabras = ["python", "programacion", "computadora", "desarrollo", "codigo"]
    palabra_secreta = random.choice(palabras).lower()
    letras_adivinadas = set()
    intentos_restantes = 7

    print("\n--- ¡Juego del Ahorcado Simplificado! ---")
    print("Adivina la palabra. Tienes 7 intentos.")

    while intentos_restantes > 0:
        palabra_mostrada = "".join([letra if letra in letras_adivinadas else "_" for letra in palabra_secreta])
        print(f"\nPalabra: {palabra_mostrada}")
        print(f"Intentos restantes: {intentos_restantes}")
        print(f"Letras adivinadas: {', '.join(sorted(list(letras_adivinadas)))}")

        if palabra_mostrada == palabra_secreta:
            print("\n¡Felicidades! ¡Adivinaste la palabra!")
            break

        intento_letra = input("Adivina una letra: ").lower()

        if len(intento_letra) != 1 or not intento_letra.isalpha():
            print("Por favor, ingresa una sola letra válida.")
            continue

        if intento_letra in letras_adivinadas:
            print("Ya adivinaste esa letra. ¡Intenta con otra!")
        elif intento_letra in palabra_secreta:
            print(f"¡Bien! '{intento_letra}' está en la palabra.")
            letras_adivinadas.add(intento_letra)
        else:
            print(f"'{intento_letra}' no está en la palabra. Pierdes un intento.")
            letras_adivinadas.add(intento_letra) 
            intentos_restantes -= 1
    else:
        print(f"\n¡Se acabaron los intentos! La palabra secreta era: {palabra_secreta}")

juego_ahorcado_simplificado()