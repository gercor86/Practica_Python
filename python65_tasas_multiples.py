#Tasa multiples
def tasas_multiples():#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    tasas_metros = {#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        "cm": 0.01,#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        "km": 1000,#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        "pulgada": 0.0254,#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        "pies": 0.3048,#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        "millas": 1609.34#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    }#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    print("\n === Conversor de unidades multiples ===")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    print("Unidades disponibles: ", ",".join(tasas_metros.keys()))#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    try:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        valor = float(input("Ingrese el valor a convertir: "))#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        unidad_origen = input("Ingrese la unidad de origen (ej. cm, km): ").lower()#GERMANC.DEV 
        if unidad_origen not in tasas_metros:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            print("La unidad que eligio no es valida.")#GERMANC.DEV GERMANC.DEV 
            return#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        valor_en_metros = valor * tasas_metros[unidad_origen]#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print(f"\n{valor:.2f} {unidad_origen} es igual a {valor_en_metros:.2f} metros.")#GERMANC.DEV 
    except ValueError:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print("Datos incorrectos, tiene que ser números solamente.")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    except Exception as e:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print(f"Un error inesperado el programa se cerro: {e}")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
tasas_multiples()#GERMANC.DEV GERMANC.DEV GERMANC.DEV