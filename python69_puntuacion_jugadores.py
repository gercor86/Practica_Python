#Puntuación para jugadores
def puntuacion_jugadores():#GERMANC.DEV GERMANC.DEV
    puntuaciones = {}#GERMANC.DEV GERMANC.DEV
    while True:#GERMANC.DEV GERMANC.DEV
        print("\n === Puntuación de jugadores === ")#GERMANC.DEV GERMANC.DEV
        print("1. Agregar o Actualizar puntuación.")#GERMANC.DEV GERMANC.DEV
        print("2. Ver todas la puntiaciones.")#GERMANC.DEV GERMANC.DEV
        print("3. Salir.")#GERMANC.DEV GERMANC.DEV
        opcion = input("Seleccione una opción: ")#GERMANC.DEV GERMANC.DEV
        if opcion == "1":#GERMANC.DEV GERMANC.DEV
            nombre_jugador = input("Ingrese el nombre del jugador: ").capitalize()#GERMANC.DEV GERMANC.DEV
            try:#GERMANC.DEV GERMANC.DEV
                puntuacion = int(input(f"Ingrese la puntuación para {nombre_jugador}: "))#GERMANC.DEV GERMANC.DEV
                if puntuacion < 0:#GERMANC.DEV GERMANC.DEV
                    print("La puntuacion no puede ser menor a cero.")#GERMANC.DEV GERMANC.DEV
                    continue#GERMANC.DEV GERMANC.DEV
                puntuaciones[nombre_jugador] = puntuacion#GERMANC.DEV GERMANC.DEV
                print(f"Puntuación de {nombre_jugador} es o esta actualizada a {puntuacion}.")#GERMANC.DEV GERMANC.DEV
            except ValueError:#GERMANC.DEV GERMANC.DEV
                print("La puntuación es incorrenta, vuelva a ingresar.")#GERMANC.DEV GERMANC.DEV
        elif opcion == "2":#GERMANC.DEV GERMANC.DEV
            if not puntuaciones:#GERMANC.DEV GERMANC.DEV
                print("No hay puntuaciones anotadas.")#GERMANC.DEV GERMANC.DEV
            else:#GERMANC.DEV GERMANC.DEV
                print("\n === PUNTUACIONES DE JUGADORES ===")#GERMANC.DEV GERMANC.DEV
                jugadores_ordenados = sorted(puntuaciones.items(), key=lambda item: item[1], reverse=True)#GERMANC.DEV GERMANC.DEV
                for jugador, score in jugadores_ordenados:#GERMANC.DEV GERMANC.DEV
                    print(f"{jugador}: {score} puntos.")#GERMANC.DEV GERMANC.DEV
        elif opcion == "3":#GERMANC.DEV GERMANC.DEV
            print("Salio del programa, adios.")#GERMANC.DEV GERMANC.DEV
            break#GERMANC.DEV GERMANC.DEV
        else:#GERMANC.DEV GERMANC.DEV
            print("Opción no valida, vuelva intentarlo.")#GERMANC.DEV GERMANC.DEV
puntuacion_jugadores()#GERMANC.DEV GERMANC.DEV