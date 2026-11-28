#Recetario simple.
def recetario_simple():#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
    recetas = {}#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
    while True:#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
        print("\n === Libro de recetas ===")#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
        print("1. Agregar una receta")#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
        print("2. Ver recetas")#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
        print("3. Ver todas las recetas")#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
        print("4. Salir del programas")#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
        opcion = input("Seleccione una opción: ")#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
        if opcion == "1":#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
            nombre_receta = input("Ingresa el nombre de la receta: ").capitalize()
            ingredientes_str = input("Ingresa los ingredientes separados por comas (,) (ej: sal, arroz...): ")
            ingredientes = [ing.strip().lower() for ing in ingredientes_str.split(',')]
            recetas[nombre_receta] = ingredientes#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
            print(f"Recetas {nombre_receta} 'agregada.'")
        elif opcion == "2":#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
            nombre_buscar = input("Ingresa el nombre de la receta para ver: ".capitalize())
            if nombre_buscar in recetas:#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
                print(f"\n=== Receta: {nombre_receta} ===")
                print("Ingredientes:")#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
                for ing in recetas[nombre_buscar]:#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
                    print(f"* {ing.capitalize()}")#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
            else:#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
                print(f"Receta {nombre_buscar} no encontrado.")
        elif opcion == "3":#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
            if not recetas:#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
                print("No hay recetas agregadas en el libro.")
            else:#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
                print("\n === Todas las recetas ===")
                for nombre, ing in recetas.items():#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
                    print(f"* {nombre} ({', '.join(ing)})")
        elif opcion == "4":#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
            print("Saliendo del libro, buen provecho...")
            break#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
        else:#GERMANC.DEV GERMANC.DEV GEREMANC.DEV
            print("Opción no valida, intentalo de nuevo.")
recetario_simple()#GERMANC.DEV GERMANC.DEV GEREMANC.DEV