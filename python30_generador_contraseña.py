# Generador de contraseña

import random

import string

def generar_contrasena(longitud=12, incluir_mayusculas=True, incluir_numeros=True, incluir_simbolos=True):
    caracteres = string.ascii_lowercase
    if incluir_mayusculas:
        caracteres += string.ascii_uppercase
    if incluir_numeros:
        caracteres += string.digits
    if incluir_simbolos:
        caracteres += string.punctuation

    if longitud < 1:
        raise ValueError("La longitud de la contraseña debe ser al menos 1.")
    if not caracteres:
        raise ValueError("No se han seleccionado tipos de caracteres para generar la contraseña.")

    contrasena = ''.join(random.choice(caracteres) for i in range(longitud))
    return contrasena

try:
    long = int(input("Ingresa la longitud deseada para la contraseña: "))
    usar_mayus = input("¿Incluir letras mayúsculas? (s/n): ").lower() == 's'
    usar_nums = input("¿Incluir números? (s/n): ").lower() == 's'
    usar_simb = input("¿Incluir símbolos? (s/n): ").lower() == 's'

    contrasena_generada = generar_contrasena(long, usar_mayus, usar_nums, usar_simb)
    print(f"Tu contraseña generada es: {contrasena_generada}")

except ValueError as e:
    print(f"Error: {e}")
except Exception as e:
    print(f"Ocurrió un error inesperado: {e}")