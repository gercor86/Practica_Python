# Lista por tareas estados
def gestor_tareas_estado():
    tareas = []#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    while True:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print("\n=== Gestor de Tareas Estado ===")
        print("1. Añadir tarea")
        print("2. Ver todas las tareas")
        print("3. Marcar tarea como completada")
        print("4. Salir")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        opcion = input("Elige una opción: ")
        if opcion == '1':#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            descripcion = input("Ingresa la descripción de la nueva tarea: ")
            tareas.append({"descripcion": descripcion, "completada": False})
            print(f"Tarea '{descripcion}' añadida como pendiente.")
        elif opcion == '2':#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            if not tareas:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                print("No hay tareas en la lista.")
            else:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                print("\n--- Tu Lista de Tareas ---")
                for i, tarea in enumerate(tareas, 1):
                    estado = "Completada" if tarea["completada"] else "Pendiente"
                    print(f"{i}. {tarea['descripcion']} - [{estado}]")
        elif opcion == '3':#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            if not tareas:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                print("No hay tareas para marcar.")
                continue#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            print("\n=== Tareas Pendientes ===")
            tareas_pendientes_indices = []
            for i, tarea in enumerate(tareas, 1):
                if not tarea["completada"]:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                    print(f"{i}. {tarea['descripcion']}")
                    tareas_pendientes_indices.append(i)
            if not tareas_pendientes_indices:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                print("No hay tareas pendientes.")
                continue#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            try:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                num_tarea = int(input("Ingresa el número de la tarea a marcar como completada: "))
                if num_tarea in tareas_pendientes_indices:
                    tareas[num_tarea - 1]["completada"] = True
                    print(f"Tarea '{tareas[num_tarea - 1]['descripcion']}' marcada como completada.")
                else:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                    print("Número de tarea inválido o la tarea ya está completada.")
            except ValueError:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                print("Entrada inválida. Por favor, ingresa un número.")
        elif opcion == '4':#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            print("Saliendo del gestor de tareas. ¡Adiós!")
            break#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        else:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            print("Opción inválida. Por favor, intenta de nuevo.")
gestor_tareas_estado()#GERMANC.DEV GERMANC.DEV GERMANC.DEV