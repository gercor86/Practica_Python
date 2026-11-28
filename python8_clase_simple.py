# Clase simple.

class Gato:
    def __init__(self, nombre, raza):
        self. nombre = nombre
        self.raza = raza
        
    def miau(self):
        print(f"{self.nombre} dice: MIAUUUU")
        
mi_gato = Gato("Arturo", "Angora")

print(f"Mi gato se llama, {mi_gato.nombre}, y el es un {mi_gato.raza}.")

mi_gato.miau()