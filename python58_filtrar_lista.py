# Lista de numero separando pares y impares
def filtrar_numeros():#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
    numeros_str = input("Ingresar los numero separados por espacio: ")#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
    try:#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
        numeros = [int(num) for num in numeros_str.split()]#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
        if not numeros:#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
            print("La lista esta vacia.")#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
            return#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
        pares = [num for num in numeros if num % 2 == 0]#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
        impares = [num for num in numeros if num % 2 != 0]#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print(f"\nLa lista ingresada es: {numeros}")#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print(f"Numeros pares: {pares}")#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print(f"Numeros impares: {impares}")#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
    except ValueError:#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print("Los datos ingresados no son correctos.")#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
    except Exception as e:#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print("Ocurrio un error durante la ejecucion: {e}")#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
print("=== Lista de filtrados de numeros pares y impares ===")#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
filtrar_numeros()#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV