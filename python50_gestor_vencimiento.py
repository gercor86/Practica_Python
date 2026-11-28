# Programa de gestor de vencimientos.

from datetime import datetime

class Tarea:
    def __init__(self, descripcion, fecha_vencimiento_str):
        self.descripcion = descripcion
        try:
            self.fecha_vencicimiento = datetime.strptime(fecha_vencimiento_str, "%Y-%m-%d")
        except ValueError:
            raise ValueError('Formato de fecha incorrecto. Usar YYYY-MM-DD (2023-11-21).')
        self.completada = False

    def marcar_completada(self):
        '''Se marca la tarea completada.'''
        self.completada = True
    
    def mostrar_info(self):
        '''Muestra la información'''
        estado = 'Completada' if self.completada else 'Pendiente'
        print(f'Descripción: {self.descripcion}, Vence: {self.fecha_vencicimiento.strftime('%Y-%m-%d')}, Estado: {estado}')

def gestor_tareas():
    tareas = []
    while True:
        print('\n ---- Gestor ----')
        print('1- Añadir tarea.')
        print('2- Ver las lista de tareas.')
        print('3- Marcar tarea como completada.')
        print('4- Salir del programa.')
        opcion = input('Selecciones una opción')

        if opcion == '1':
            descripcion = input('Ingresa la descripción de la tarea: ')
            fecha_vencimiento = input('Ingresa la fecha de vencimiento (YYYY-MM-DD) (2023-03.11): ')
            try:
                nueva_tarea = Tarea(descripcion, fecha_vencimiento)
                tareas.append(nueva_tarea)
                print(f'Tarea {descripcion} añadida')
            except ValueError as e:
                print(f'Error: {e}')
        elif opcion == '2':
            if not tareas:
                print('No hay tarea en la lista.')
            else:
                print('\n ---- Lista de tarea ----')
                for i, t in enumerate(tareas, 1):
                    print(f'{i}.', end=' ')
                    t.mostrar_info()
        elif opcion == '3':
            if not tareas:
                print('No hay tareas en la lista para marcar.')
                continue
            ver_todas = ''
            if len(tareas)>0:
                print('\n ---- Tus lista de tareas ----' )
                for i, t in enumerate(tareas, 1):
                    print(f'{i}.', end='')
                    t.mostrar_info()
            try:
                indice = int(input('Ingresa el número de la tarea que desea marcar completada: '))-1
                if 0 <= indice < len(tareas):
                    tareas[indice].marcar_completada()
                    print(f'Tarea: {tareas[indice].descripcion} seleccionada como marcada.')
                else:
                    print('Número de tarea incorrecto.')
            
            except ValueError:
                print('Error en el número. Ingrese de nuevo el número.')
            
        elif opcion == '4':
            print('Saliendo del programa gestor de vencimiento.')
            break
        else:
            print('Opción incorrecta. Volve a intentar.')
        
gestor_tareas()