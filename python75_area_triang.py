#Funcion calcular area y base * altura de un triangulo
def area_triangulo(base, altura): #GERMANC.DEV
    return (base * altura) / 2
def calcular():#GERMANC.DEV
    print("=== Area de un triagulo ===")
    try:
        b = float(input("Base: "))
        a = float(input("Altura: "))
        print(f"El area es igual a: {area_triangulo (b, a)}")
    except ValueError: #GERMANC.DEV
        print("Entrada no valida.")
calcular()