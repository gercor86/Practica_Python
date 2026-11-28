# Buscador de palabras en el texto

def buscar_palabra_en_el_texto():
    texto = input('Ingresa el texto: ').lower()
    
    palabra_buscar = input('Ingresar la palabra a buscar: ').lower()
    
    conteo = texto.count(palabra_buscar)
    
    print(f'\nLa palabra {palabra_buscar} aparece {conteo} veces en el texto.')

print('---- Conteo de palabras ----')

buscar_palabra_en_el_texto()