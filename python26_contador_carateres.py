# Contador de caracteres.

def contar_caracteres(cadena):
    frecuencia = {}
    for caracter in cadena:
        frecuencia[caracter] = frecuencia.get(caracter, 0) +1
    return frecuencia

texto_ejemplo = "Arturo"
frecuencias = contar_caracteres(texto_ejemplo)

print(f"Frecuencia de caracteres en {texto_ejemplo}: ")
for char, count in frecuencias.items():
    print(f"{char}: {count}")