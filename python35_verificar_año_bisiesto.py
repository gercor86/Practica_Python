# Verificar año bisiesto v 0.1

def es_bisiesto(anio):
    
    if(anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0):
        return True
    
    else:
        return False
    

try:
    anio_ingresado = int(input('Ingersa un año para verificar si es bisiesto: '))
    
    if anio_ingresado <=0:
        print('Por favor ingresa un año positivo.')
    elif es_bisiesto(anio_ingresado):
        print(f'El año {anio_ingresado} es un año bisiesto.')
    else:
        print(f'El año {anio_ingresado} no es un año bisiesto.')

except ValueError:
    print('El dato ingresado no es valido. Por favor ingresa correctamente el numero.')