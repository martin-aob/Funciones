#13. Escribir un programa que reciba una cadena de caracteres y devuelva un diccionario con cada palabra que contiene y su frecuencia. 
# Escribir otra función que reciba el diccionario generado con la función anterior y devuelva una tupla con la palabra más repetida y su frecuencia.

def contar_palabras(cadena):
    # Pasamos todo a minúsculas y separamos por espacios
    palabras = cadena.lower().split()
    dicc = {}
    for palabra in palabras:
        dicc[palabra] = dicc.get(palabra, 0) + 1
    return dicc


def palabra_mas_repetida(diccionario):
    if not diccionario:
        return None  # si está vacío
    palabra = max(diccionario, key=diccionario.get)
    return (palabra, diccionario[palabra])


# Ejemplo de uso:
texto = "Python es genial y Python es divertido porque Python es muy poderoso"
frecuencias = contar_palabras(texto)
print("Diccionario de frecuencias:", frecuencias)

mas_repetida = palabra_mas_repetida(frecuencias)
print("Palabra más repetida y frecuencia:", mas_repetida)
