# inventario de productos.

class Producto:
    def __init__(self, nombre, precio, cantidad):
        if precio < 0 or cantidad < 0:
            raise ValueError("El precio y la cantidad no pueden ser negativos.")
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    def mostrar_info(self):
        """Muestra la información de los producto."""
        print(f"Producto: {self.nombre}, Precio: ${self.precio:.2f}, Cantidad: {self.cantidad}")

def gestion_inventario():
    inventario = []
    while True:
        print("\n--- Gestión de Inventario ---")
        print("1. Añadir producto")
        print("2. Ver todos los productos")
        print("3. Salir")
        opcion = input("Elige una opción: ")

        if opcion == '1':
            nombre = input("Ingresa el nombre del producto: ")
            try:
                precio = float(input("Ingresa el precio del producto: $"))
                cantidad = int(input("Ingresa la cantidad del producto: "))
                nuevo_producto = Producto(nombre, precio, cantidad)
                inventario.append(nuevo_producto)
                print(f"Producto '{nombre}' añadido al inventario.")
            except ValueError as e:
                print(f"Entrada inválida: {e}. Por favor, ingresa valores numéricos válidos para precio y cantidad.")
        elif opcion == '2':
            if not inventario:
                print("El inventario está vacío.")
            else:
                print("\n--- Productos en Inventario ---")
                for prod in inventario:
                    prod.mostrar_info()
        elif opcion == '3':
            print("Saliendo del programa.")
            break
        else:
            print("Opción inválida. Intenta de nuevo.")

gestion_inventario()