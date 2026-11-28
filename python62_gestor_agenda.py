# Gestor de agenda
def agenda():#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    contactos = {}#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    while True :#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print("\n === Agenda de Contactos ===")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print("1. Añadir contacto.")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print("2. Ver contactos.")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print("3. Buscar contactos.")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print("4. Salir de la agenda.")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        opcion = input("Elija una opción: ")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        if opcion == "1":#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            nombre = input("Ingresa el nombre del contacto: ")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            apellido = input("Ingresa el apellido del contacto: ")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            email = input("Ingresa el email del contacto: ")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            telefono = input("Ingersa el numero del contacto: ")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            contactos[nombre] = {"apellido": apellido, "email": email, "telefono": telefono}
            print(f"Contacto {nombre} añadido")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        elif opcion == "2":#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            if not contactos:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                print("La libreta no tiene ningun contacto.")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            else:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                print("=== Contactos ===")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                for nombre, info in contactos.items():#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                    print(f"Nombre: {nombre}")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                    print(f"Apellido: {apellido}")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                    print(f"Email: {info['email'] if info ['email'] else 'No tiene'}")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                    print(f"Telefono: {info['telefono']}")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                    print('='*40)#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        elif opcion == '3':#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            nombre_buscar = input("Ingrese el nombre del contac#GERMANC.DEV GERMANC.DEV GERMANC.DEVto para buscar: ")
            if nombre_buscar in contactos:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                info = contactos[nombre_buscar]#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                print(f"\n=== Información del contacto {nombre_buscar} ===")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                print(f"Nombre: {info['nombre']}")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                print(f"Apellido: {info['apellido']}")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                print(f"Email: {info['email'] if info ['email'] else 'No tiene'}")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                print(f"Telefono: {info['telefono']}")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            else:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                print(f"Contacto {nombre_buscar} no s#GERMANC.DEV GERMANC.DEV GERMANC.DEVe encontro")
        elif opcion == '4':#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            print("Estas afuera del programa. Adios")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            break#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        else:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            print("La opción elegida no es correcta.")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
agenda()#GERMANC.DEV GERMANC.DEV GERMANC.DEV