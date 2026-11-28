# Gestor de lista de compras.

def gestor_lista_compras():
    lista_compras = []

    while True:
        print('\n ---- Gestor de lista de compras ----.')
        print('1- Añadir artículo.')
        print('2- Ver lista.')
        print('3- Eliminar artículo.')
        print(('4- Salir del programa.'))

        opcion = input('Seleccione una opción: ')

        if opcion == '1':
            articulo = input('Ingresa el nombre del artículo: ')
            lista_compras.append(articulo)
            print(f'{articulo} se agrego a la lista.')
        
        elif opcion == '2':
            if not lista_compras:
                print('La lista de comprar se encuentra vacia.')
            else:
                print('\n ---- Tu lista de compras ----')
                for i, item in enumerate(lista_compras, 1):
                    print(f'{i}. {item}')
        
        elif opcion == '3':
            if not lista_compras:
                print('La lista de comprar se encuentra vacia.')
                continue
            print('\n ---- Lista de articulos para eliminar ----')
            for i, item in enumerate(lista_compras, 1):
                print(f'{i}. {item}')
            
            try:
                indice_eliminar = int(input('Ingresar el número de la lista para eliminar: ')) -1
                if 0 <= indice_eliminar < len (lista_compras):
                    articulo_eliminado = lista_compras.pop(indice_eliminar)
                    print(f'{articulo_eliminado}, se borro de la lista.')
                
                else:
                    print('El número ingresado es incorrecto.')
            except ValueError:
                print(f'Entrada invalida. Ingresa de nuevo el número')
        elif opcion == '4':
            print('Saliendo del gestor de compras. Vuelva pronto.')
            break
        else:
            print('Opción invalida. Vuelve a intentar.')

gestor_lista_compras()