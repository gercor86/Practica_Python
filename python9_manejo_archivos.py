# Manejo de archivos.

nombre_archivo = "ejemplo_py.txt"
contenido = "Hola, hoy es 29 de septiembre de 2025\n Esta nublado."

# Escribir en el archivos

try:
    with open(nombre_archivo, "w") as archivo:
        archivo.write(contenido)
        print(f"Contenido escrito en el archivo llamado '{nombre_archivo}' correctamente.")
except IOError as e:
    print(f"Error al escribir en el archivo: {e}")
    
#   Leer archivo

    try:
        with open(nombre_archivo, "r") as archivo:
            contenido_leido = archivo.read
            print(f"\nContenido leido de '{nombre_archivo}': ")
            print(contenido_leido)
            
    except FileNotFoundError:
        print(f"El archivo buscado con el nombre '{nombre_archivo}' no se encontro.")
    except IOError:
        print(f"Se ha producido un error al leer el archivo {e}")