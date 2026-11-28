# Conversor de moneda.

def convertir_moneda():
    try:
        cantidad = float(input('Ingresa la cantidad a convertir: '))
        moneda_origen = input('Ingresa la moneda de origen (ej. USD): ').upper()
        moneda_destino = input('Ingresa la moneda de destino (ej. EUR): ').upper()
        tasa_cambio = float(input(f'Ingresa la tasa de cambio {moneda_origen} a {moneda_destino} (ej. 500 si 1 USD = 500 EUR): '))
        
        if cantidad < 0 or tasa_cambio <=0:
            print('La cantidad y la tasa de cambio debe ser valores positivos.')
            return
        
        cantidad_convertida = cantidad * tasa_cambio
        print(f'\n{cantidad:.2f} {moneda_origen} es igual a {cantidad_convertida:.2f} {moneda_destino}')
        
    except ValueError:
        print('Entrada invalida. Por favor, ingresa valores númericos para la cantidad y la tasa de cambio.')
    
    except Exception as e:
        print(f'Ocurrio un error inesperado: {e}')
    
print('---- Conversor de monedas (Solo Euro y Dolar) ----')

convertir_moneda()