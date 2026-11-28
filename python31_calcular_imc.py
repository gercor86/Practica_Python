# Calcular indice de masa corporal

def calcular_imc():
    try:
        peso = float(input('Ingresa tu peso en kilogramos (ej. 65.0): '))
        
        altura = float(input('Ingresa tu altura en metros(ej. 1.65): '))
        
        if peso <= 0 or altura <= 0:
            print('El peso y la altura deben ser valores positivos.')
            return
        
        imc = peso / (altura**2)
        print(f'\nTu IMC es:{imc:.2f}')
        
        if imc < 18.5:
            print('Clasificación: Bajo Peso')
        elif 18.5 <= imc < 24.9:
            print('Clasificación: Peso normal')
        elif 25 <= imc < 29.9:
            print('Clasificación: Sobrepeso.')
        else:
            print('Obesidad')
    except ValueError:
        print('Entrada invalidad. Por favor, ingresa valores numéricos para peso y altura.')
    except Exception as e:
        print(f"Ocurrio un error inesperado: {e}")
    
print("---- Calculadora de Índice de Masa Corporal (IMC) ----")
calcular_imc()