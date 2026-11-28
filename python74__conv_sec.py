#Conversor de segundos
def conversor(segundos_totales):#GERMANC.DEV
    horas = segundos_totales // 3600#GERMANC.DEV
    minutos = (segundos_totales % 3600) // 60#GERMANC.DEV
    segundos = segundos_totales % 60#GERMANC.DEV
    return horas, minutos, segundos#GERMANC.DEV
def empezar_conversion():#GERMANC.DEV
    print("=== CONVERSOR DE SEGUNDOS ===")#GERMANC.DEV
    try:#GERMANC.DEV
        s = int(input("Ingresa la cantidad de segundos: "))#GERMANC.DEV
        h, m, sec = conversor(s)#GERMANC.DEV
        print(f"Resultado: {h} horas, {m} minutos, {sec} segundos.")#GERMANC.DEV
    except ValueError:#GERMANC.DEV
        print("Solo se puede usar números enteros.")#GERMANC.DEV
empezar_conversion()#GERMANC.DEV