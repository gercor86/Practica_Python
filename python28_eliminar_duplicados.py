#Eliminar duplicados.

def eliminar_duplicados(lista):
    elementos_unicos = []
    vistos = set()
    for elemento in lista:
        if elemento not in vistos:
            elementos_unicos.append(elemento)
            vistos.add(elemento)
        return elementos_unicos
    
mi_lista = [1, 2, 3, 4, 5, 6, 5, 2, 3, 5]
lista_sin_duplicados = eliminar_duplicados(mi_lista)

print(f'Lista original: {mi_lista}')
print(f'Lista sin duplicados: {lista_sin_duplicados}')