#Frecuencia de palabras
def contador_freciencia():#GERMANC.DEV GERMANC.DEV
    texto = input("Ingresa un texto: ").lower()#GERMANC.DEV GERMANC.DEV
    palabras = ''.join(c if c.isalnum() else ' ' for c in texto).split()
    frecuencia_palabras = {}#GERMANC.DEV GERMANC.DEV
    for palabra in palabras:#GERMANC.DEV GERMANC.DEV
        if palabra:#GERMANC.DEV GERMANC.DEV
            frecuencia_palabras[palabra]= frecuencia_palabras.get(palabra, 0) + 1
    print("\n === frecuencia de palabras ===")#GERMANC.DEV GERMANC.DEV
    if not frecuencia_palabras:#GERMANC.DEV GERMANC.DEV
        print("No hay palabras ingresadas en el texto")#GERMANC.DEV GERMANC.DEV
    else:#GERMANC.DEV GERMANC.DEV
        palabras_ordenadas = sorted(frecuencia_palabras.items(), key = lambda item: item[1], reverse = True)
        for palabra, conteo in palabras_ordenadas:#GERMANC.DEV GERMANC.DEV
            print(f"{palabra}: {conteo}")#GERMANC.DEV GERMANC.DEV
contador_freciencia()#GERMANC.DEV GERMANC.DEV