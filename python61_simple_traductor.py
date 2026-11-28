#Traductor simple.
def traductor():#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    diccionario = {#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        'hello': 'hola',#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        'dog':'perro',#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        'cat': 'gato',#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        'sky': 'cielo',#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        'german': 'aleman',#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        'book': 'libro'#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    }#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    print("\n=== Traducto simple Inglés a Español ===")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    print("Palabras disponibles para traducir: ", ','.join(diccionario.keys()))#GERMANC.DEV 
    palabra_ingles = input("Ingresa una palabra: ").lower()#GERMANC.DEV GERMANC.DEV 
    if palabra_ingles in diccionario:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        traduccion = diccionario[palabra_ingles]#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print(f"La palabra significa: {palabra_ingles}, es {traduccion}.")
    else:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print(f"La palabra ingresada{palabra_ingles}, no esta en el diccionario.")
traductor()#GERMANC.DEV GERMANC.DEV GERMANC.DEV