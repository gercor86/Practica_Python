# Calculadora basica.

def calculadora():
    try:
        num1= float(input("Ingresa el primer numero: "))
        operacion = input("Ingresa la operacion ( +, -, /, *): ")
        num2 = float(input("Ingresa el primer numero: "))
        
        if operacion == "+":
            resultado = num1 + num2
        elif operacion == "-":
            resultado = num1 - num2
        elif operacion == "*":
            resultado = num1 * num2
        elif operacion == "/":
            if num2 == 0:
                print("Error: No se puede dividir por cero.")
                return
            resultado = num1 / num2
        else:
            print("Operacion invalida. Puede usar los caracteres +, -, /, *")
            return
        
        print(f"El resultado de la operación es: {resultado}")
    
    except ValueError:
        print("La entrada es invalida. Solo es valido numeros.")
    except Exception as e:
        print(f"Ocurrio un error inesperado: {e}")
    
print("Bienvenido a la calculadora básica.")
    
calculadora()  