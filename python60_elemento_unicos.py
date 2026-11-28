#Elemento unicos de una lista.
def obtener_elementos():#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV       
    elementos_str = input("Ingresa una lista de elementos, separado por espacio: ")
    lista_original = elementos_str.split()#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
    if not lista_original:#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print("La lista se encuentra vacia.")
        return#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
    #GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
    elementos_unicos = list(set(lista_original))#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
    print(f"\nLista original: {lista_original}")#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
    print(f"Elmentos unicos: {elementos_unicos}")#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
print("=== Obtener Elementos Únicos de una lista ===")#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
obtener_elementos()#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV