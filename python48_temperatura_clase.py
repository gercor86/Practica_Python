# temperatura clase

class Temperatura:
    def __init__(self, valor, unidad = 'C'):
        if unidad.upper() not in ['C', 'F']:
            raise ValueError('Unidad ingresada no valida, volver a intentar.')
        self.valor = valor
        self.unidad = unidad.upper()
    
    def a_celsius(self):
        '''Convierte la temperatura a Celsius.'''
        if self.unidad == 'C':
            return self.valor
        else: # Es Fahreheit
            return (self.valor - 32) * 5/9
    
    def a_fahreheit(self):
        '''Convierte la temperatura a Fahreheit.'''
        if self.unidad == 'F':
            return self.valor
        else:
            return (self.valor * 9/5) + 32
    
    def mostrar(self):
        '''Muestra los valores de las temperaturas, en C° y F°'''
        if self.unidad == 'C':
            print(f'{self.valor:.2f}°C es igual a {self.a_fahreheit():.2f}°F.')
        else:
            print(f'{self.valor:.2f}°F es a {self.a_celsius():.2f}°C')
    
def conversor_temperatura_clase():
    try:
        temp_valor = float(input('Ingresa el valor de la temperatura: '))
        temp_unidad = input('Ingresa el valor de la unidad (C para Celsius y F para Fahreheit): ').upper()

        mi_temperatura = Temperatura(temp_valor, temp_unidad)
        mi_temperatura.mostrar()

    except ValueError as e:
        print(f'Error: {e} en el ingreso de la medida. Volve a ingresar.')

    except Exception as e:
        print(f'Ocurrio un error en el programa {e}')

print('--- Conversor de temperatura (Basado en clase.) ----')

conversor_temperatura_clase()