# Calculadora de edad en dias y horas

from datetime import datetime

def calcular_edad():
    try:
        fecha_nacimiento_str = input('Ingresar tu fecha de nacimiento YYYY-MM-DD: ')
        fecha_nacimento = datetime.strptime(fecha_nacimiento_str, '%Y-%m-%d')
        
        fecha_actual = datetime.now()
        
        if fecha_nacimento > fecha_actual:
            print('La fecha de nacimiento no puede ser en el futuro.')
            return
        
        diferecia = fecha_actual - fecha_nacimento
        
        dias = diferecia.days
        
        horas = dias * 24 + diferecia.seconds // 3600
        
        print(f'\Horas vivo aproximadamente: ')
        print(f'{dias} dias')
        print(f'{horas} horas')
        
    except ValueError:
        print('El valor ingresado es incorrecto, vuelva a ingresar los datos. En formato YYYY-MM-DD.')
    except Exception as e:
        print(f'Ocurrio un error no esperado: {e}')

print('----Calculadora de Edad en dias y horas. ----')

calcular_edad()