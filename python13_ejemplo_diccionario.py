# Ejemplo de diccionario

persona = {
    "Nombre": "German",
    "Ciudad": "Resistencia"
}

print("Informacion de la persona: ")
print(f"Nombre: {persona['Nombre']}")
print(f"Ciudad: {persona['Ciudad']}")

#Añadir un nuevo clave valor
persona["Email"]= "python@python.com"
print(f"Email agregado: {persona['Email']}")