#Contar elementos de una lista y cuantas veces aparece
def contar_elementos():#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    elementos_str = input("Ingresar la lista de elementos separado por espacios: ")
    lista_original = elementos_str.split()#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    if not lista_original:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print("La lista esta vacia.")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        return#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    elemmentos_contar = input("Ingresa los elementos que deseas contar: ")
    conteo = lista_original.count(elemmentos_contar)#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    print(f"\nLa lista ingresada es: {lista_original}")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    print(f"El elemento {elemmentos_contar} aparece {conteo} veces en la lista.")
print("=== Elementos repetidos en una lista ===")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
contar_elementos()#GERMANC.DEV GERMANC.DEV GERMANC.DEV