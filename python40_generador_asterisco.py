# Generardor de astericos

def generar_triangulo_astericos():
    try:
        altura = int(input('Ingresar al altura  del triangulo (número entero positivo): '))
        
        if altura <=0:
            print('La altura debe ser número entero positivo.')
            return
        
        print('\n--- Tu triangulo de Arestico ---')
        for i in range(1, altura + 1):
            print('*' * i)
    
    except ValueError:
        print('Entrada  invalida. Por favor, ingresa un número entero.')
    
    except Exception as e:
        print(f'Ocurrio un error insesperado: {e}')

print('--- Generador  de tríangulo de asterisco ---')

generar_triangulo_astericos()