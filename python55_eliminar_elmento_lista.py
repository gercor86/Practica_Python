#Elemento a eliminar de la lista.
def eleminar_elemento_lista():#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    elementos_str = input("Ingresar elementos separados por espacio: ")
    lista_original = elementos_str.split()#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    if not lista_original:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print("La lista esta vacia.")
        return#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    elementos_eliminar = input("Ingresar que elemento desea eliminar: ")
    nueva_lista = [item for item in lista_original if item != elementos_eliminar]
    print(f"\nLista original: {lista_original}")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    print(f"\nElemento borrado: {elementos_eliminar}")
    print(f"Lista despues que se elimino: {nueva_lista}")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
print("=== Elementos eliminados por lista === ")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
eleminar_elemento_lista()#GERMANC.DEV GERMANC.DEV GERMANC.DEV