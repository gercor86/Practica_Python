#Se crea un perfil de usuario.
def creador_usuario():#GERMANC.DEV GERMANC.DEV
    perfil = {}#GERMANC.DEV GERMANC.DEV
    print("\n === CREACION DE USUARIO ===")#GERMANC.DEV GERMANC.DEV
    print("Ingrese sus datos.")#GERMANC.DEV GERMANC.DEV
    perfil['nombre'] = input("Nombre: ")#GERMANC.DEV GERMANC.DEV
    perfil['edad'] = input("Edad: ")#GERMANC.DEV GERMANC.DEV
    perfil['ciudad'] = input("Ciudad: ")#GERMANC.DEV GERMANC.DEV
    perfil['pais'] = input("Pais: ")#GERMANC.DEV GERMANC.DEV
    print("\n === Perfil del usuario ===")#GERMANC.DEV GERMANC.DEV
    for clave, valor in perfil.items():#GERMANC.DEV GERMANC.DEV
        if isinstance(valor, list):#GERMANC.DEV GERMANC.DEV
            print(f"{clave.capitalize()}: {','.join([h.strip().capitalize() for h in valor])}")
        else:#GERMANC.DEV GERMANC.DEV
            print(f"{clave.capitalize()}: {valor}")#GERMANC.DEV GERMANC.DEV
creador_usuario()#GERMANC.DEV GERMANC.DEV