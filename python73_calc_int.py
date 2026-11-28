#Calculadora de interes#GERMANC.DEV
def calculadora_interes(capital, tasa, tiempo):#GERMANC.DEV 
    return(capital * tasa * tiempo) / 100#GERMANC.DEV
def menu_interes():#GERMANC.DEV
    print("=== Calculadora de interes simple ===")#GERMANC.DEV
    try:#GERMANC.DEV
        p = float(input("Ingrese el capital inicial: "))#GERMANC.DEV
        r = float(input("Ingrese la tasa de interes anual (%): "))#GERMANC.DEV
        t = float(input("Ingrese el tiempo en años: "))#GERMANC.DEV
        interes = calculadora_interes(p, r, t)#GERMANC.DEV
        print(f"El monto generado es: {interes:.2f}")#GERMANC.DEV
        print(f"Monto total final: ${p + interes:.2f}")#GERMANC.DEV
    except ValueError:#GERMANC.DEV
        print("Los datos ingresados son correctos.")#GERMANC.DEV
menu_interes()#GERMANC.DEV