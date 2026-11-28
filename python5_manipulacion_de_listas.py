# manipulación de listas

frutas = ["Manzana", "Banana", "Frutilla", "Cereza"]

print(f'Lista original:{frutas}')

# Añadir un elemento
frutas.append("Mandarina")

print(f"Despues de agragar la mandarina: {frutas}")

#Eliminar un elemento

frutas.remove('Banana')
print(f"Despues de eliminar la fruta banana: {frutas}")

#acceder a lista de elmentos.

print(f"El primer elemento de la lista es el 0 y esta la fruta: {frutas[0]}")

#Interar la lista
print("Todas las frutas de la lista son: ")
for fruta in frutas:
    print(fruta)