#Gestor de inventario básico
def gestor_basico():#GERMANC.DEV GERMANC.DEV
    inventario = {}#GERMANC.DEV GERMANC.DEV
    while True:#GERMANC.DEV GERMANC.DEV
        print("\n=== Gestor de invetario Básico ===")#GERMANC.DEV GERMANC.DEV
        print("1. Añadir o Actualizar producto.")#GERMANC.DEV GERMANC.DEV
        print("2. Ver inventario.")#GERMANC.DEV GERMANC.DEV
        print("3. Salir del programa.")#GERMANC.DEV GERMANC.DEV
        opcion = input("Elija una opción: ")#GERMANC.DEV GERMANC.DEV
        if opcion == "1":#GERMANC.DEV GERMANC.DEV
            nombre_producto = input("Nombre del producto que desea agregar: ").capitalize()#GERMANC.DEV GERMANC.DEV
            try:#GERMANC.DEV GERMANC.DEV
                cantidad = int(input(f"Ingrese la cantidad de {nombre_producto}: "))#GERMANC.DEV GERMANC.DEV
                if cantidad <0:#GERMANC.DEV GERMANC.DEV
                    print("La canidad no puede ser menor a 0.")#GERMANC.DEV GERMANC.DEV
                    continue#GERMANC.DEV GERMANC.DEV
                inventario[nombre_producto] = inventario.get(nombre_producto, 0) + cantidad#GERMANC.DEV GERMANC.DEV
                print(f"{nombre_producto} Actulizado la cantidad nueva {inventario[nombre_producto]}.")#GERMANC.DEV GERMANC.DEV
            except ValueError:#GERMANC.DEV GERMANC.DEV
                print("Cantidad inválidad. Tiene que ser número entero.")#GERMANC.DEV GERMANC.DEV
        elif opcion == "2":#GERMANC.DEV GERMANC.DEV
            if not inventario:#GERMANC.DEV GERMANC.DEV
                print("El inventario se encuentra vacío.")#GERMANC.DEV GERMANC.DEV
            else:#GERMANC.DEV GERMANC.DEV
                print("\n=== Estado actual de inventario ===")#GERMANC.DEV GERMANC.DEV
                for producto, cantidad in inventario.items():#GERMANC.DEV GERMANC.DEV
                    print(f"{producto}: {cantidad} unidades")#GERMANC.DEV GERMANC.DEV
        elif opcion == "3":#GERMANC.DEV GERMANC.DEV
            print("Saliste del programa.")#GERMANC.DEV GERMANC.DEV
            break#GERMANC.DEV GERMANC.DEV
        else:#GERMANC.DEV GERMANC.DEV
            print("Opción incorrecta. Vuelve a intentar.")#GERMANC.DEV GERMANC.DEV
gestor_basico()#GERMANC.DEV GERMANC.DEV