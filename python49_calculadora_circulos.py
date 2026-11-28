# Calculadora de circulos.

import math

class Circulo:
    def __init__(self, radio):
        if radio <= 0:
            raise ValueError('El radio debe ser un valor de número positivo.')
        self.radio = radio
    
    def calcular_area(self):
        '''Se calcula el área del circulo.'''
        return math.pi * (self.radio **2)

    def calcular_circuferencia(self):
        '''Se calcula la circuferencia del círculo'''
        return 2 * math.pi * self.radio

def calcular_circulo():
    try:
        radio = float(input('Ingresa el radio del círculo: '))

        mi_circulo = Circulo(radio)

        area = mi_circulo.calcular_area()
        circunferencia = mi_circulo.calcular_circuferencia()
        
        print(f'\n Para un circulo con radio = {radio:.2f}: ')
        print(f'Área: {area:.2f}')
        print(f'Circunferencia: {circunferencia:.2f}')
    
    except ValueError as e:
        print(f'Error: {e}, ingresa un valor numérico positivo para el radio.')
    
    except Exception as e:
        print(f'Ocurrio un error en el programa: {e}')

print('---- Calculadora de Área y Circuferencia de Circulos. ----')

calcular_circulo()
