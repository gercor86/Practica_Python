# Se une las listas mediante concatenacion
def concatenar_lista(): #GERMANC.DEV GERMANC.DEV GERMANC.DEV
    lista1_str = input("Ingresa una serie de palabras para la primera lista: ")
    lista2_str = input("Ingresa una serie de palabras para la segunda lista: ")
#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    lista1 = lista1_str.split()#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    lista2 = lista2_str.split()#GERMANC.DEV GERMANC.DEV GERMANC.DEV
#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    lista_concatenada = lista1 + lista2#GERMANC.DEV GERMANC.DEV GERMANC.DEV
#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    print(f"\nPrimera lista: {lista1}")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    print(f"Segunda lista: {lista2}")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    print(f"Lista concatenadas: {lista_concatenada}")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
print("== Concanetacion de listas ==")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
concatenar_lista() #GERMANC.DEV GERMANC.DEV GERMANC.DEV