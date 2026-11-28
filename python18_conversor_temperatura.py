# Conversor de temperatura

def celsius_a_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

try:
    temp_celsius = float(input("Ingresa la temperatura en Celsius:"))
    temp_fahrenheit = celsius_a_fahrenheit(temp_celsius)
    print(f"{temp_celsius}°C es igual a {temp_fahrenheit:.2f}°F")
except:
    print("La entrada fue invalida. Ingresar un valor aceptable para la temperatura.")