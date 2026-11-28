# Gestor de contactos

class Contacto:
    def __init__(self, nombre, telefono, email=''):
        self.nombre = nombre
        self.telefono = telefono
        self.email = email
        
    def mostrar_info(self):
        '''Muestra la información del contacto.'''
        print(f'Nombre: {self.nombre} \nTeléfono: {self.telefono} \nEmail: {self.email if self.email else 'N/A'}')
        
def gestor_contacto():
    contactos = []
    while True:
        print('\n ---- Gestor de contactos ----')
        print('1- Agregar contacto nuevo.')
        print('2- Ver todos los contactos.')
        print('3- Buscar contacto por nombre.')
        print('4- Salir del gestor.')
        opcion = input('Selecciona una opción: ')

        if opcion == '1':
            nombre = input('Ingresa el nombre del contacto: ')
            telefono = input('Ingresa el teléfono del contacto: ')
            email = input('Ingresa el email del contacto: ')
            nuevo_cantacto = Contacto(nombre, telefono, email)
            contactos.append(nuevo_cantacto)
            print(f'Contacto {nombre} se agrego a la lista.')
        
        elif opcion == '2':
            if not contactos:
                print('No hay ningun contacto cargado en la lista.')
            else:
                print('\n --- Lista de contactos ---')
                for cont in contactos:
                    cont.mostrar_info()
        
        elif opcion == '3':
            nombre_buscar = input('Ingresa el nombre del contacto para buscar en la lista: ').lower()
            encontrados = [c for c in contactos if c.nombre.lower() == nombre_buscar]
            if encontrados:
                print('--- Contactos encontrados ---')
                for cont in encontrados:
                    cont.mostrar_info()
            else:
                print(f'No se encontro contacto {nombre_buscar}.')
        
        elif opcion == '4':
            print('Saliendo del gestor.')
            break

        else:
            print('Opción invalida. Vuelve a intentar.')

gestor_contacto()