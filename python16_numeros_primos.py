# numeros primos

# Indicando que el usuario ingrese los datos

def es_primo(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5)+1):
        if num % i ==0:
            False
    return True

try:
    numero_digitado = int(input("Ingresa un numero: "))
    if es_primo(numero_digitado):
        print(f"El numero digitado {numero_digitado} es primo.")
    else:
        print(f"El numero digitado {numero_digitado} no es primo.")

except ValueError:
    print("Verifica si ingresaste un numero.")