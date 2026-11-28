def encontrar_max_min():
    numero_str = input("Ingresar la lista de numero separados por espacio: ")
    try:#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
        numeros = [float(num) for num in numero_str.split()]
        if not numeros:#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
            print("La lista esta vacia. No hay numeros")
            return#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
        max_valor = max(numeros)#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
        min_valor = min(numeros)
        print(f"\nLa lista ingresada es: {numeros}")#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print(f"\nEl valor maximo del numero es: {max_valor}")
        print(f"\nEl valor minimo del numero es: {min_valor} ")
    except ValueError:#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print("Error, tiene haber espacio entre los numeros.")
    except Exception as e:#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print(f"Ocurrio un error inesperado: {e}")
print("=== Encontrar Maximo y Mínimo en una Lista ===")
encontrar_max_min()#GERMANC.DEV GERMANC.DEV GERMANC.DEV GERMANC.DEV