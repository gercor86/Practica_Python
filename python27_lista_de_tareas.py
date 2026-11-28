# lista de tareas

tareas = []

def mostrar_menu():
    print("\n ----Lista de Tareas----")
    print("1. Añadir tarea")
    print("2. Ver tareas")
    print("3. Salir")
    print("-"*20)

def anadir_tarea():
    tarea = input("Ingresa una nueva tarea: ")
    tareas.append(tarea)
    print(f"Tarea '{tarea}' agregada")

def ver_tarea():
    if not tareas:
        print("No hay tareas agregadas a la lista.")
    else:
        print("\n -- Tus tareas --")
        for i, tarea in enumerate(tareas, 1):
            print(f"{i}. {tarea}")
            print("-"*20)

def lista_de_tarea():
    while True:
        mostrar_menu()
        opcion = input("Elige una opcion: ")
        
        if opcion == '1':
            anadir_tarea()
        elif opcion == '2':
            ver_tarea()
        elif opcion == '3':
            print('Hasta luego, programa cerrado.')
            break
        else:
            print('Opción no valida, inteta de nuevo.')

lista_de_tarea()