# ordenar lista de numeros

def ordenar_numeros():
    numeros_str = input('Ingresar los números separados por espacios (ej. 4 6 7): ')
    
    try:
        numeros = [float(num) for num in numeros_str.split()]
        
        if not numeros:
            print('No se ingresaron números para ordenar.')
            return
        
        numeros.sort()
        
        print(f'\nNúmeros ordenados: {numeros}')
        
    except ValueError:
        print('Entrada invalida. Asegúrate de ingresar solo números.')
    
    except Exception as e:
        print(f'Ocurrio un error inesperado: {e}')
        

print('---- Ordenador de lista de Números ----')

ordenar_numeros() 