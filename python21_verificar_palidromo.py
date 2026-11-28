# Verificar Palidromo.

def es_palidromo(cadena):
    cadena_limpia = " ".join(filter(str.isalnum, cadena)).lower()
    
    return cadena_limpia == cadena_limpia[::-1]

# Ejemplos

texto1 = "Hoy es "
texto2 = "lunes"
texto3 = "diecisiete", "de noviembre"
texto4 = "dos mil veinti cinco"

print(f"'{texto1}' es un palidromo: {es_palidromo(texto1)}")
print(f"'{texto2}' es un palidromo: {es_palidromo(texto2)}")
print(f"'{texto3}' es un palidromo: {es_palidromo(texto3)}")
print(f"'{texto4}' es un palidromo: {es_palidromo(texto4)}")