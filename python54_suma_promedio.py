#Programa de suma y promedio de lista-
def suma_y_promedio(): #GERMANC.DEV GERMANC.DEV GERMANC.DEV
    nuemros_str = input("Ingresa los nùmeros separados por espacio: ")
    try:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        numeros = [float(num) for num in nuemros_str.split()]
        if not numeros:
            print("La lista esta vacia.")
            return#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        total_suma = sum(numeros)
        promedio = total_suma / len(numeros)
        print(f"\nLa lista integrada es: {numeros}")
        print(f"La suma de los numeros es: {total_suma:.2f}")
        print(f"El promedio de los numeros es: {promedio:.2f}")
    except ValueError:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print("Error, solo se admiten numeros.")
    except Exception as e:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print(f"Ocurrio un error el programa se debe cerrar: {e}")
print("=== Calculadora de Promedio y suma lista ====")
suma_y_promedio()#GERMANC.DEV GERMANC.DEV GERMANC.DEV
