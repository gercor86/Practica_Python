# Objeto auto

class Auto:
    def __init__(self, marca, modelo, anio):
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.motor_encendido = False

    def mostrar_info(self):
        """Muestra la información del coche."""
        estado_motor = "encendido" if self.motor_encendido else "apagado"
        print(f"Coche: {self.marca} {self.modelo} ({self.anio}), Motor: {estado_motor}")

    def encender_motor(self):
        """Enciende el motor del auto."""
        if not self.motor_encendido:
            self.motor_encendido = True
            print(f"El motor del {self.marca} {self.modelo} se ha encendido.")
        else:
            print(f"El motor del {self.marca} {self.modelo} ya está encendido.")

    def apagar_motor(self):
        """Apaga el motor del auto."""
        if self.motor_encendido:
            self.motor_encendido = False
            print(f"El motor del {self.marca} {self.modelo} se ha apagado.")
        else:
            print(f"El motor del {self.marca} {self.modelo} ya está apagado.")

def control_auto():
    marca = input("Ingresa la marca del auto: ")
    modelo = input("Ingresa el modelo del auto: ")
    try:
        anio = int(input("Ingresa el año del auto: "))
        mi_auto = Auto(marca, modelo, anio)
    except ValueError:
        print("Año inválido. Se usará 2020 por defecto.")
        mi_auto = Auto(marca, modelo, 2020)

    while True:
        mi_auto.mostrar_info()
        print("\n--- Control del Auto ---")
        print("1. Encender motor")
        print("2. Apagar motor")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            mi_auto.encender_motor()
        elif opcion == '2':
            mi_auto.apagar_motor()
        elif opcion == '3':
            print("Saliendo del control del auto.")
            break
        else:
            print("Opción inválida. Intenta de nuevo.")

control_auto()