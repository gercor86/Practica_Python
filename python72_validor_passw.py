#Validor de contraseñas.
def segura(password):#GERMANC.DEV
    tiene_numero =any(char.isdigit() for char in password)#GERMANC.DEV
    longitud = len(password) >=8#GERMANC.DEV
    return tiene_numero and longitud#GERMANC.DEV
def solicitar_pass():#GERMANC.DEV
    print("=== Validor de contraseñas ===")#GERMANC.DEV
    p = input("Ingresa una contraseña para validar (minimo 8 caracteres 1 número): ")#GERMANC.DEV
    if segura(p):#GERMANC.DEV
        print("La contraseña es segura.")#GERMANC.DEV
    else:#GERMANC.DEV
        print("Su contraseña es debil.")#GERMANC.DEV
solicitar_pass()#GERMANC.DEV