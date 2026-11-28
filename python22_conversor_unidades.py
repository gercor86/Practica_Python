# conversor de unidades

def cm_a_pulgadas(cm):
    # 1 pulgada mide 2.54 centimetros
    pulgadas = cm /2.54
    return pulgadas

try:
    longitud_cm = float(input("Ingresa la longitud en centimetros: "))
    longitud_pulgadas = cm_a_pulgadas(longitud_cm)
    print(f"{longitud_cm} cm es igual a {longitud_pulgadas:2f} pulgadas.")
except ValueError:
    print("Los datos ingresados no son validos, verificar.")
    