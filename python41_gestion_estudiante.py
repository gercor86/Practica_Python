# Gestionar estudiante.

class Estudiante:
    def __init__(self, nombre, edad,grado):
        self.nombre = nombre
        self.edad = edad
        self.grado = grado
        
    def mostrar_info(self):
        '''Muestra la información del estudiante.'''
        print(f'Nombre {self.nombre }, Edad: {self.edad}, Grado: {self.grado}')
        
def sistema_gestionar_estudiante():
    estudiantes = []
    while True:
        print('\n--- Sistema de gestión de Estudiante ---')
        print('1. Añadir estudiante.')
        print('2. Ver todos los estudiantes.')
        print('3. Salir.')
        opcion = input('Elige una opción: ')
        
        if opcion == '1':
            nombre = input('Ingresar el nombre y apellido del estudiante: ')
            try:
                edad = int(input('Ingresar la edad del estudiante: '))
                grado = input('Ingresar el grado del estudiante: ')
                nuevo_estudiante = Estudiante(nombre, edad, grado)
                estudiantes.append(nuevo_estudiante)
                print(f'Estudiante {nombre} añadido.')
            except ValueError:
                print('Ingresa un edad con numero entero sin coma.')
        elif opcion == '2':
            if not estudiantes:
                print('No hay estudientes registrados')
            else:
                print('\n--- Lista de estudiantes ---')
                for est in estudiantes:
                    est.mostrar_info()
        elif opcion == '3':
            print('Saliendo del sistema.')
            break
        else:
            print('Opción incorrecta, intenta de nuevo.')

sistema_gestionar_estudiante()