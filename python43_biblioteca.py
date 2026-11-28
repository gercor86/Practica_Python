# Biblioteca

class Libro:
    def __init__(self, titulo, autor, isbn):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn

    def mostrar_info(self):
        '''Muestra la info del libro'''
        print(f"Titulo: {self.titulo}, Autor: {self.autor}, ISBN: {self.isbn}")

def gestion_biblioteca():
    biblioteca = []
    while True:
        print('\n --- Gestión de Biblioteca ---')
        print('1- Añadir libro.')
        print('2- Ver la lista de libros.')
        print('3- Salir del programa.')
        opcion = input('Elija una opción: ')

        if opcion == '1':
            titulo = input('Ingresa el titulo del libro:')
            autor = input('Ingresar el nombre del autor: ')
            isbn = input('Ingresar el ISBN del libro: ')
            nuevo_libro = Libro(titulo, autor, isbn)
            biblioteca.append(nuevo_libro)
            print(f'Nuevo libro {titulo}, se agrego a la lista.')

        elif opcion == '2':
            if not biblioteca:
                print('No hay libros cargados.')
            else:
                print('\n --- Lista de libros ---')
                for libro in biblioteca:
                    libro.mostrar_info()
        
        elif opcion == '3':
            print('Programa cerrado.')
            break
        
        else:
            print("La opción elejida es invalida. Vuelva a elegir.")

gestion_biblioteca()