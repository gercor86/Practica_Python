# Fibonacci

def generar_fibonacci(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    else:
        secuencia = [0, 1]
        while len(secuencia) < n:
            siguiente = secuencia[-1] + secuencia[-2]
            secuencia.append(siguiente)
        return secuencia

try:
    cantidad_numeros = int(input("¿Cuántos números de Fibonacci quieres generar? "))
    if cantidad_numeros < 0:
        print("Por favor, ingresa un número positivo.")
    else:
        fib_secuencia = generar_fibonacci(cantidad_numeros)
        print(f"Los primeros {cantidad_numeros} números de Fibonacci son: {fib_secuencia}")
except ValueError:
    print("Entrada inválida. Por favor, ingresa un número entero.")

