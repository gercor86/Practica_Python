# cuenta bancaria basica.

class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self.saldo = saldo_inicial
        print(f"Cuenta de {self.titular} creada con saldo inicial de ${self.saldo:.2f}.")

    def depositar(self, cantidad):
        """Deposita una cantidad en la cuenta."""
        if cantidad > 0:
            self.saldo += cantidad
            print(f"Depósito de ${cantidad:.2f} realizado. Nuevo saldo: ${self.saldo:.2f}.")
        else:
            print("La cantidad a depositar debe ser positiva.")

    def retirar(self, cantidad):
        """Retira una cantidad de la cuenta si hay fondos suficientes."""
        if cantidad > 0:
            if self.saldo >= cantidad:
                self.saldo -= cantidad
                print(f"Retiro de ${cantidad:.2f} realizado. Nuevo saldo: ${self.saldo:.2f}.")
            else:
                print("Fondos insuficientes.")
        else:
            print("La cantidad a retirar debe ser positiva.")

    def consultar_saldo(self):
        """Muestra el saldo actual de la cuenta."""
        print(f"Saldo actual de {self.titular}: ${self.saldo:.2f}.")

def sistema_bancario():
    nombre_titular = input("Ingresa el nombre del titular de la cuenta: ")
    try:
        saldo_ini = float(input("Ingresa el saldo inicial de la cuenta: $"))
        mi_cuenta = CuentaBancaria(nombre_titular, saldo_ini)
    except ValueError:
        print("Saldo inicial inválido. Se creará la cuenta con saldo 0.")
        mi_cuenta = CuentaBancaria(nombre_titular)

    while True:
        print("\n--- Operaciones Bancarias ---")
        print("1. Depositar")
        print("2. Retirar")
        print("3. Consultar Saldo")
        print("4. Salir")
        opcion = input("Elige una opción: ")

        if opcion == '1':
            try:
                cantidad = float(input("Ingresa la cantidad a depositar: $"))
                mi_cuenta.depositar(cantidad)
            except ValueError:
                print("Cantidad inválida.")
        elif opcion == '2':
            try:
                cantidad = float(input("Ingresa la cantidad a retirar: $"))
                mi_cuenta.retirar(cantidad)
            except ValueError:
                print("Cantidad inválida.")
        elif opcion == '3':
            mi_cuenta.consultar_saldo()
        elif opcion == '4':
            print("Gracias por usar el sistema bancario.")
            break
        else:
            print("Opción inválida. Intenta de nuevo.")

sistema_bancario()