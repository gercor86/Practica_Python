#DICCIONARIO DE SINÓNIMO Y ANTÓNIMO
def diccionario_sin_ant():#GERMANC.DEV GERMANC.DEV
    diccionario_palabra={#GERMANC.DEV GERMANC.DEV
        "bonito":{"sinonimos": ["hermoso", "bello"], "antonimos": ["feo", "desagradable"]},#GERMANC.DEV 
        "grande": {"sinonimos": ["enorme", "gigante"], "antonimos": ["pequeño", "diminuto"]},#GERMANC.DEV 
        "feliz": {"sinonimos": ["alegre", "contento"], "antonimos": ["triste", "infeliz"]},#GERMANC.DEV 
        "rapido": {"sinonimos": ["veloz", "ligero"], "antonimos": ["lento", "despacio"]}#GERMANC.DEV
    }#GERMANC.DEV GERMANC.DEV
    print("\n === Diccionario de Sinómino y Antónimo ===")#GERMANC.DEV GERMANC.DEV
    print("Palabras disponible:", ", ".join(diccionario_palabra.keys()))#GERMANC.DEV GERMANC.DEV
    while True:#GERMANC.DEV GERMANC.DEV
        palabra_buscar = input("\nIngresa una palabra para buscar (o salir para cerrar): ").lower()#GERMANC.DEV
        if palabra_buscar == 'salir':#GERMANC.DEV GERMANC.DEV
            print("Salio del programa.")#GERMANC.DEV GERMANC.DEV
            break#GERMANC.DEV GERMANC.DEV
        if palabra_buscar in diccionario_palabra:#GERMANC.DEV GERMANC.DEV
            info = diccionario_palabra[palabra_buscar]#GERMANC.DEV GERMANC.DEV
            print(f"\nInformación para {palabra_buscar}:")#GERMANC.DEV GERMANC.DEV
            print(f" Sinonimos: {", ".join(info['sinonimos'])}")#GERMANC.DEV GERMANC.DEV
            print(f" Antonimos: {", ".join(info['antonimos'])}")#GERMANC.DEV GERMANC.DEV
        else:#GERMANC.DEV GERMANC.DEV
            print(f"La palabra {palabra_buscar} no esta en la lista.")#GERMANC.DEV GERMANC.DEV
diccionario_sin_ant()#GERMANC.DEV GERMANC.DEV