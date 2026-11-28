# Suma de numero hasta N numeros

try:
    n = int(input("Ingresa un numero entero positivo: "))
    if n < 0:
        print("Por favor, ingresar un numero positivo.")
    else:
        suma_total = 0
        for i in range (1, n + 1):
            suma_total += i
            print(f"La suma total de los numeros del 1 al {n} es: {suma_total}")
except ValueError:
        print("Valor de entrada invalido.")