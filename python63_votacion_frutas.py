#Programa votacion de frutas.
def sistema_votacion():#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    votos_frutas = {}#GERMANC.DEV GERMANC.DEV GERMANC.DEV
    print("Ingresa tu fruta favorita, para salir escribir salir.")
    while True:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        fruta = input("Vota por una fruta: ").lower()#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        if fruta == "salir":#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            print("Estas fuera del programa. Adios")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            break#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        if fruta:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            votos_frutas[fruta] = votos_frutas.get(fruta, 0) + 1
            print(f"Voto registrado para {fruta}.")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        else:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            print("¡Tiene que ser una fruta valida!")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        print(".\n === Resultado de la votación ===")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        if not votos_frutas:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            print(f"No hay votos realizados.")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
        else:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
            frutas_ordenadas = sorted(votos_frutas.items(), key = lambda item: item[1], reverse= True)
            for fruta, contaeo in frutas_ordenadas:#GERMANC.DEV GERMANC.DEV GERMANC.DEV
                print(f"{fruta.capitalize()}:{contaeo} votos")#GERMANC.DEV GERMANC.DEV GERMANC.DEV
sistema_votacion()#GERMANC.DEV GERMANC.DEV GERMANC.DEV