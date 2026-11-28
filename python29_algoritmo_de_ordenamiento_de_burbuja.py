# Algoritmo de ordenamiento de burbuja

def bubble_sort(arr):
    n = len(arr)
    # Recorrer todos los elementos de la lista
    for i in range(n):
        # Los últimos i elementos ya están en su lugar
        for j in range(0, n - i - 1):
            # Recorrer la lista de 0 a n-i-1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

numeros_desordenados = [64, 34, 25, 12, 22, 11, 90]
print(f"Lista desordenada: {numeros_desordenados}")

numeros_ordenados = bubble_sort(numeros_desordenados)
print(f"Lista ordenada (Burbuja): {numeros_ordenados}")