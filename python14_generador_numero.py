# Generador de numeros.

import random

min_val = 1

max_val = 100

numero_aleatorio = random.randint(min_val, max_val)

print(f"Se ha generado el numero indicado entre {min_val} y {max_val}")
print(f" El numero es: {numero_aleatorio}")