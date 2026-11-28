# Contador de vocales.

def contar_vocales(cadena):
    vocales = "aeioAEIOU"
    contador = 0
    for caracter in cadena:
        if caracter in vocales:
            contador +=1
    return contador
    
texto_ejemplo = "Hoy se reabrio la estacion de servicios."
numeros_vocales = contar_vocales(texto_ejemplo)

print(f"La cadena '{texto_ejemplo}' tiene {numeros_vocales} vocales.")
