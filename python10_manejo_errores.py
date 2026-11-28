# Manejo de errores.

def dividir (a, b):
    try:
        resultado = a / b   
        print(f"El resultado de la division es: {resultado}")

    except ZeroDivisionError:
        print(f"! Error no se puede realizar esa operacion por el numero 0.")
    except TypeError:   
        print(f"Uno de los datos incresados no coincide. Ambos tiene que ser numeros.")
    except Exception as e:
        print(f"Ocurrio un error inesperado: {e}")
    finally:
        print(f"La operacion solicitada se a realizado con exito.")

dividir(20, 5)
dividir(20, 0)
dividir(20, "g") 