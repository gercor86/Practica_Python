# Ordenar numeros.
def ordenar_numeros_personales():
    numeros_str = input("Ingresa una lista de numeros, separado por espacios: ")
    try: #GERMANC.DEV GERMANC.DEV GERMANC.DEV
        numeros = [float(num) for num in numeros_str.split()]
        if not numeros:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            print("No se registraron números para ordenar.")
            return
        while True:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            orden = input("¿Ordenar los numeros de forma asendente presionar (a) o desendente (d)? ").upper()
            if orden in ['A', 'D']:
                break
            else:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                print("Opcion incorrecta. Solo se admite A, a o D, d.")
        if orden == 'A':
            numeros.sort() # Ordenada los numeros ascendente.
            print(f"\nNúmeros ordenados de forma ascendente: {numeros}")
        else:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            numeros.sort(reverse=True) # Ordena de forma desendente.
            print(f"\nNúmeros ordenados de forma desendente: {numeros}")
    except ValueError:
        print(f"Error. Verificar datos ingresados. Separados por espacios.")
    except Exception as e:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print(f"El programa se cerro: {e}")
print("=== Ordenador de números personales ===")
ordenar_numeros_personales()