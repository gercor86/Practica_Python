#Calcular el factorial de n de forma recursiva.
#Calcula usando la recursividad
def calcular_fact(n):#GERMANC.DEV
    if n == 0 or n == 1:#GERMANC.DEV
        return 1#GERMANC.DEV
    else:#GERMANC.DEV
        return n * calcular_fact(n -1)#GERMANC.DEV
def ejecutar():#GERMANC.DEV
    print("=== Calculadora Factorial ===")#GERMANC.DEV
    try:#GERMANC.DEV
        numero = int(input("Ingrese el número evitando que sea negativo: "))#GERMANC.DEV
        if numero < 0:#GERMANC.DEV
            print("No se puede realizar las operaciones en número negativo.")#GERMANC.DEV
        else:#GERMANC.DEV
            resultado = calcular_fact(numero)#GERMANC.DEV
            print(f"El factorial de {numero} es: {resultado}")#GERMANC.DEV
    except ValueError:#GERMANC.DEV
        print("Error en el ingreso. Solo se permite numeros enteros.")#GERMANC.DEV
ejecutar()#GERMANC.DEV