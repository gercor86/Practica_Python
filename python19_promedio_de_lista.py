# Promedio de lista.

def calcular_promedio(lista_numeros):
    if not lista_numeros:
            return 0
    return sum(lista_numeros) / len(lista_numeros)

numeros = [10, 20, 30, 40, 50]

promedio_calculado = calcular_promedio(numeros)

print(f"La lista de numeros es: {numeros}")
print(f"El numero de la lista es: {promedio_calculado:.2f}")

#Ejemplo de lista vacia.

numeros_vacios =[]
promedio_vacio = calcular_promedio(numeros_vacios)
print(f"El promedio de la lista vacia es: {promedio_vacio}")