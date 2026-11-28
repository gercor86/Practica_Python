# Generador de cuentos cortos.

def generar_cuento():
    sustantivo = input('Ingresa un sustantivo (persona, lugar, cosa):')
    verbo = input('Ingresa un verbo en pasado: ')
    adjetivo = input('Ingresa un adjetivo: ')
    lugar = input('ingresa un lugar: ')
    
    cuento = f'''
    Había una vez un {sustantivo} que estaba {verbo} en un {lugar} {adjetivo} .
    Fue un experiencia inovildable. El {sustantivo} nunca lo olvidaria'''
    
    print('\n --- Tu cuento se esta generando. ---')
    
    print(cuento)
    
    print('---- Generador de cuentos simple ----')
    
generar_cuento()