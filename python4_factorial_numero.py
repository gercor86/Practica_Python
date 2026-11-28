# Factorial de un numero

def calcular_factorial(n):
    if n == 0:
        return 1
    
    else:
        factorial = 1
        for i in range (1, n + 1):
            factorial *=i
        return factorial
    
numero = 5

resultado_factorial = calcular_factorial(numero)
print(f"El numero factorial de {numero} es {resultado_factorial}")